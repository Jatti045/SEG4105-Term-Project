"""Manager dashboard API: stock, history, alerts, rules, floor plan, fridges."""

from datetime import date, timedelta

import pytest

from tests.conftest import product_id


def test_health_and_me(client):
    assert client.get("/api/health").json() == {"status": "ok"}
    me = client.get("/api/me").json()
    assert me["role"] == "manager" and me["name"] == "Morgan Lee"


@pytest.mark.parametrize("path", ["/api/health", "/api/manager/stock", "/api/nowhere"])
def test_security_headers(client, path):
    headers = client.get(path).headers
    assert headers["x-content-type-options"] == "nosniff"
    assert headers["cross-origin-resource-policy"] == "same-origin"


def test_no_manager_is_401(client, db):
    db.execute("UPDATE users SET active = false WHERE role = 'manager'")
    assert client.get("/api/me").status_code == 401
    assert client.get("/api/manager/stock").status_code == 401


def test_catalog(client):
    products = client.get("/api/products").json()
    assert len(products) == 9
    assert {"product_id", "name", "category", "recognition_label"} <= products[0].keys()


# Stock ----------------------------------------------------------------------
def test_stock_summary_matches_items(client, db):
    body = client.get("/api/manager/stock").json()
    in_stock = db.execute(
        "SELECT count(*) AS n FROM stock_items WHERE status = 'in_stock'"
    ).fetchone()["n"]
    assert body["summary"]["total"] == in_stock
    products = [p for c in body["categories"] for p in c["products"]]
    assert sum(p["in_stock"] for p in products) == in_stock
    salmon = next(p for p in products if p["name"] == "Salmon Fillet 500g")
    assert salmon["status"] == "expired" and salmon["low_stock"] is True


# History ----------------------------------------------------------------------
@pytest.mark.parametrize("period", ["day", "week", "month", "year"])
def test_history_periods(client, period):
    body = client.get("/api/manager/history", params={"period": period}).json()
    assert body["period"] == period
    assert body["next"] is None  # the current period has no next one
    expected_buckets = {"day": 0, "year": 12}.get(period)
    if expected_buckets is not None:
        assert len(body["buckets"]) == expected_buckets
    for c in body["categories"]:
        for p in c["items"]:
            if p["used"] is not None:
                assert p["used"] == p["opening"] + p["added"] - p["closing"] - p["wasted"]


def test_history_past_week_has_next(client):
    past = (date.today() - timedelta(days=30)).isoformat()
    body = client.get("/api/manager/history", params={"period": "week", "date": past}).json()
    assert body["next"] is not None and body["totals"]["added"] > 0


def test_history_future_date_is_clamped(client):
    future = (date.today() + timedelta(days=400)).isoformat()
    body = client.get("/api/manager/history", params={"period": "day", "date": future}).json()
    assert body["start"] == body["today"]


def test_history_rejects_bad_period(client):
    assert client.get("/api/manager/history", params={"period": "decade"}).status_code == 422


# Alerts ---------------------------------------------------------------------
def test_alerts_and_checks(client):
    before = client.get("/api/manager/alerts").json()
    assert before["active"] and before["cleared"]
    # The seed leaves two weight mismatches for the check to find.
    checked = client.post("/api/manager/alerts/check").json()
    assert checked["stock_mismatch"] == 2
    # Running it again raises nothing new.
    assert client.post("/api/manager/alerts/check").json()["raised"] == 0


def test_clear_alert(client):
    alert_id = client.get("/api/manager/alerts").json()["active"][0]["alert_id"]
    r = client.post(f"/api/manager/alerts/{alert_id}/clear")
    assert r.json() == {"alert_id": alert_id, "status": "cleared"}
    assert client.post("/api/manager/alerts/999999/clear").status_code == 404


# Throw out ------------------------------------------------------------------
def test_throw_out(client, db):
    item = db.execute(
        "SELECT item_id FROM stock_items WHERE status = 'in_stock' LIMIT 1"
    ).fetchone()["item_id"]
    url = f"/api/manager/items/{item}/throw-out"
    assert client.post(url, json={"reason": "spoiled"}).json() == {
        "item_id": item,
        "status": "wasted",
    }
    assert (
        db.execute("SELECT reason FROM waste_records WHERE item_id = %s", (item,)).fetchone()[
            "reason"
        ]
        == "spoiled"
    )
    assert client.post(url, json={"reason": "spoiled"}).status_code == 409  # already gone
    assert (
        client.post("/api/manager/items/999999/throw-out", json={"reason": "other"}).status_code
        == 404
    )
    assert client.post(url, json={"reason": "eaten"}).status_code == 422


# Rules ----------------------------------------------------------------------
def test_rules_crud(client, db):
    milk = product_id(db, "Milk 2L")
    rules = client.get("/api/manager/rules").json()
    assert rules["default_expiry_warning_days"] == 2
    r = client.put(
        f"/api/manager/rules/{milk}", json={"low_stock_threshold": 5, "expiry_warning_days": 3}
    )
    assert r.status_code == 200 and r.json()["low_stock_threshold"] == 5
    assert client.delete(f"/api/manager/rules/{milk}").json() == {
        "product_id": milk,
        "deleted": True,
    }
    assert client.delete(f"/api/manager/rules/{milk}").status_code == 404
    # Creating a rule for a product without one.
    assert (
        client.put(
            f"/api/manager/rules/{milk}", json={"low_stock_threshold": 1, "expiry_warning_days": 1}
        ).status_code
        == 200
    )


@pytest.mark.parametrize(
    "body",
    [
        {"low_stock_threshold": -1, "expiry_warning_days": 1},
        {"low_stock_threshold": 1, "expiry_warning_days": 999},
        {"low_stock_threshold": "a lot", "expiry_warning_days": 1},
        {},
    ],
)
def test_rules_validation(client, body):
    assert client.put("/api/manager/rules/1", json=body).status_code == 422


def test_rule_for_missing_product(client):
    assert (
        client.put(
            "/api/manager/rules/999999", json={"low_stock_threshold": 1, "expiry_warning_days": 1}
        ).status_code
        == 404
    )


# Floor plan and fridges -----------------------------------------------------
def test_floor(client):
    fridges = client.get("/api/manager/floor").json()
    assert [f["name"] for f in fridges] == ["Walk-in 1", "Reach-in 2"]
    assert all(len(f["rows"]) > 0 for f in fridges)
    assert sum(f["active_alerts"] for f in fridges) > 0


def test_update_fridge(client):
    r = client.patch("/api/manager/fridges/1", json={"name": "  Walk-in A  ", "plan_x": 10})
    assert r.status_code == 200 and r.json()["name"] == "Walk-in A" and r.json()["plan_x"] == 10


@pytest.mark.parametrize(
    ("fridge", "body", "status"),
    [
        (1, {}, 422),  # nothing to change
        (1, {"name": "   "}, 422),  # blank
        (1, {"plan_x": 990}, 422),  # falls off the plan
        (1, {"plan_w": 5}, 422),  # too small
        (999, {"name": "Ghost"}, 404),
    ],
)
def test_update_fridge_rejects(client, fridge, body, status):
    assert client.patch(f"/api/manager/fridges/{fridge}", json=body).status_code == status


def test_create_fridge(client):
    body = {
        "name": "Bar fridge",
        "location": "Bar",
        "plan_x": 100,
        "plan_y": 100,
        "plan_w": 80,
        "plan_h": 60,
        "shelves": 2,
        "rows_per_shelf": 3,
    }
    r = client.post("/api/manager/fridges", json=body)
    assert r.status_code == 201 and r.json()["rows"] == 6 and r.json()["status"] == "offline"
    config = client.get(f"/api/fridges/{r.json()['fridge_id']}/configuration").json()
    assert len(config["rows"]) == 6 and config["rows"][0]["label"] == "Shelf 1, Row 1"


def test_create_fridge_off_plan(client):
    body = {
        "name": "Big",
        "location": "Back",
        "plan_x": 900,
        "plan_y": 0,
        "plan_w": 200,
        "plan_h": 60,
        "shelves": 1,
        "rows_per_shelf": 1,
    }
    assert client.post("/api/manager/fridges", json=body).status_code == 422
