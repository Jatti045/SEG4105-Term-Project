"""Fridge-facing API: configuration, readings (multipart uploads), and recognition."""

import json
from datetime import UTC, datetime, timedelta

import pytest

from tests.conftest import image, product_id, row_id

WALK_IN = "Walk-in 1"


def post_reading(client, fridge_id, rows, images, taken_at=None):
    """rows: [(row_id, weight_g)]; images: {row_id: png bytes}."""
    reading = {"rows": [{"row_id": r, "weight_g": w} for r, w in rows]}
    if taken_at:
        reading["taken_at"] = taken_at
    files = {f"image_{r}": (f"{r}.png", png, "image/png") for r, png in images.items()}
    return client.post(
        f"/api/fridges/{fridge_id}/readings", data={"reading": json.dumps(reading)}, files=files
    )


def test_list_fridges(client):
    fridges = client.get("/api/fridges").json()
    assert len(fridges) == 2 and len(fridges[0]["rows"]) == 6


# Configuration --------------------------------------------------------------
def test_get_configuration(client):
    assert len(client.get("/api/fridges/1/configuration").json()["rows"]) == 6
    assert client.get("/api/fridges/999/configuration").status_code == 404


def test_switch_row_product_retires_items(client, db):
    milk_row = row_id(db, WALK_IN, "Shelf 1, Row 1")
    cheddar = product_id(db, "Cheddar Block 400g")
    r = client.put(
        "/api/fridges/1/configuration", json={"rows": [{"row_id": milk_row, "product_id": cheddar}]}
    )
    change = r.json()["rows"][0]
    assert change["changed"] is True and change["removed_items"] == 6
    left = db.execute(
        "SELECT count(*) AS n FROM stock_items WHERE row_id = %s AND status = 'in_stock'",
        (milk_row,),
    )
    assert left.fetchone()["n"] == 0


def test_unassign_and_same_product(client, db):
    milk_row = row_id(db, WALK_IN, "Shelf 1, Row 1")
    milk = product_id(db, "Milk 2L")
    same = client.put(
        "/api/fridges/1/configuration", json={"rows": [{"row_id": milk_row, "product_id": milk}]}
    )
    assert same.json()["rows"][0]["changed"] is False
    cleared = client.put(
        "/api/fridges/1/configuration", json={"rows": [{"row_id": milk_row, "product_id": None}]}
    )
    assert cleared.json()["rows"][0]["product"] is None


@pytest.mark.parametrize("case", ["other_fridge", "no_product", "duplicate", "empty"])
def test_configuration_rejects(client, db, case):
    mine = row_id(db, WALK_IN, "Shelf 1, Row 1")
    theirs = row_id(db, "Reach-in 2", "Shelf 1, Row 1")
    milk = product_id(db, "Milk 2L")
    rows = {
        "other_fridge": [{"row_id": theirs, "product_id": milk}],
        "no_product": [{"row_id": mine, "product_id": 999}],
        "duplicate": [{"row_id": mine, "product_id": milk}, {"row_id": mine, "product_id": None}],
        "empty": [],
    }[case]
    assert client.put("/api/fridges/1/configuration", json={"rows": rows}).status_code == 422


def test_configuration_rejects_removed_product(client, db):
    free_row = row_id(db, WALK_IN, "Shelf 3, Row 2")
    milk = product_id(db, "Milk 2L")
    db.execute("UPDATE products SET active = false WHERE product_id = %s", (milk,))
    r = client.put(
        "/api/fridges/1/configuration", json={"rows": [{"row_id": free_row, "product_id": milk}]}
    )
    assert r.status_code == 422 and "removed from the catalog" in r.json()["detail"][0]


def test_configuration_unknown_fridge(client):
    assert (
        client.put(
            "/api/fridges/999/configuration", json={"rows": [{"row_id": 1, "product_id": 1}]}
        ).status_code
        == 404
    )


# Readings -------------------------------------------------------------------
def test_reading_removes_used_and_expired_items(client, db):
    milk_row = row_id(db, WALK_IN, "Shelf 1, Row 1")
    salmon_row = row_id(db, WALK_IN, "Shelf 3, Row 1")
    r = post_reading(
        client,
        1,
        [(milk_row, 2 * 2100), (salmon_row, 0)],
        {milk_row: image("milk_2l.png"), salmon_row: image("empty.png")},
    )
    assert r.status_code == 200, r.text
    body = r.json()
    milk, salmon = body["rows"]
    assert milk["estimated_count"] == 2 and milk["used"] == 4 and milk["image_matches"] is True
    assert salmon["thrown_out"] == 1 and salmon["image_matches"] is True
    # The expired salmon is logged as system-detected waste.
    waste = db.execute(
        "SELECT w.user_id, w.reason FROM waste_records w JOIN stock_items s USING (item_id) "
        "WHERE s.row_id = %s ORDER BY w.waste_id DESC LIMIT 1",
        (salmon_row,),
    ).fetchone()
    assert waste == {"user_id": None, "reason": "expired"}
    assert len(body["missing_rows"]) == 4
    assert (
        db.execute("SELECT status FROM fridges WHERE fridge_id = 1").fetchone()["status"]
        == "online"
    )


def test_reading_adds_items(client, db):
    milk_row = row_id(db, WALK_IN, "Shelf 1, Row 1")
    r = post_reading(client, 1, [(milk_row, 8 * 2100)], {milk_row: image("milk_2l.png")})
    assert r.json()["rows"][0]["added"] == 2


def test_reading_flags_wrong_product_in_image(client, db):
    milk_row = row_id(db, WALK_IN, "Shelf 1, Row 1")
    r = post_reading(client, 1, [(milk_row, 6 * 2100)], {milk_row: image("cheddar_block_400g.png")})
    assert r.json()["rows"][0]["image_matches"] is False


def test_unassigned_row_takes_recognized_product(client, db):
    free_row = row_id(db, WALK_IN, "Shelf 3, Row 2")
    r = post_reading(client, 1, [(free_row, 120)], {free_row: image("fresh_basil.png")})
    change = r.json()["rows"][0]
    assert (
        change["product"] == "Fresh Basil"
        and change["product_changed"] is True
        and change["added"] == 2
    )


def test_unassigned_row_unrecognized_image(client, db):
    free_row = row_id(db, WALK_IN, "Shelf 3, Row 2")
    unknown = image("milk_2l.png") + b"not a sample"
    change = post_reading(client, 1, [(free_row, 500)], {free_row: unknown}).json()["rows"][0]
    assert change["unrecognized"] is True and change["product"] is None


@pytest.fixture
def walk_row(db):
    """A row in fridge 1 (Walk-in 1)."""
    return row_id(db, WALK_IN, "Shelf 3, Row 2")


def test_older_reading_is_rejected(client, walk_row):
    old = (datetime.now(UTC) - timedelta(days=1)).isoformat()
    r = post_reading(client, 1, [(walk_row, 0)], {walk_row: image("empty.png")}, taken_at=old)
    assert r.status_code == 409


def test_naive_timestamp_is_utc(client, walk_row):
    future = (datetime.now(UTC) + timedelta(minutes=5)).replace(tzinfo=None).isoformat()
    r = post_reading(client, 1, [(walk_row, 0)], {walk_row: image("empty.png")}, taken_at=future)
    assert r.status_code == 200 and r.json()["taken_at"].endswith("+00:00")


def test_reading_unknown_fridge(client, walk_row):
    assert (
        post_reading(client, 999, [(walk_row, 0)], {walk_row: image("empty.png")}).status_code
        == 404
    )


def test_reading_row_from_other_fridge(client, db):
    theirs = row_id(db, "Reach-in 2", "Shelf 1, Row 1")
    assert post_reading(client, 1, [(theirs, 0)], {theirs: image("empty.png")}).status_code == 422


@pytest.mark.parametrize(
    ("data", "files"),
    [
        ({}, None),  # no reading field
        ({"reading": "{not json"}, None),  # bad JSON
        (
            {"reading": json.dumps({"rows": [{"row_id": 1, "weight_g": -5}]})},
            None,
        ),  # negative weight
        ({"reading": json.dumps({"rows": [{"row_id": 1, "weight_g": 0}]})}, None),  # missing image
        (
            {"reading": json.dumps({"rows": [{"row_id": 1, "weight_g": 0}]})},
            {"image_1": ("a.gif", b"GIF89a", "image/gif")},
        ),  # not a PNG
        (
            {
                "reading": json.dumps(
                    {"rows": [{"row_id": 1, "weight_g": 0}, {"row_id": 1, "weight_g": 0}]}
                )
            },
            None,
        ),
    ],
)
def test_reading_rejects_bad_uploads(client, data, files):
    r = client.post(
        "/api/fridges/1/readings", data=data, files=files or {"x": ("x", b"", "text/plain")}
    )
    assert r.status_code == 422


def test_reading_rejects_oversized_image(client, walk_row):
    huge = b"\x89PNG\r\n\x1a\n" + b"\0" * (10 * 1024 * 1024)
    r = post_reading(client, 1, [(walk_row, 0)], {walk_row: huge})
    assert r.status_code == 422 and "larger than 10 MB" in r.json()["detail"][0]


# Recognition ----------------------------------------------------------------
def test_recognition_endpoint(client):
    r = client.post(
        "/api/recognition", files={"image": ("m.png", image("milk_2l.png"), "image/png")}
    )
    assert r.json()["product"] == "Milk 2L"
    r = client.post("/api/recognition", files={"image": ("e.png", image("empty.png"), "image/png")})
    assert r.json()["recognized"] is True and r.json()["label"] is None
    bad = client.post("/api/recognition", files={"image": ("x.txt", b"hello", "text/plain")})
    assert bad.status_code == 422


def test_recognition_rejects_oversized_image(client):
    huge = b"\x89PNG\r\n\x1a\n" + b"\0" * (10 * 1024 * 1024)
    assert (
        client.post("/api/recognition", files={"image": ("h.png", huge, "image/png")}).status_code
        == 413
    )


def test_recognition_samples(client):
    samples = client.get("/api/recognition/samples").json()
    assert len(samples) == 10
    first = client.get(samples[0]["url"])
    assert first.status_code == 200 and first.headers["content-type"] == "image/png"


@pytest.mark.parametrize("name", ["nope.png", "..%2Foutputs.json", "..%2F..%2Fmain.py"])
def test_sample_image_rejects_unknown_names(client, name):
    assert client.get(f"/api/recognition/samples/{name}").status_code == 404
