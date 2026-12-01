"""Product catalog management: add, edit, remove, restore."""

import pytest

from tests.conftest import product_id

NEW_PRODUCT = {
    "name": "Butter 454g",
    "category_id": 1,
    "unit": "block",
    "unit_weight_g": 470,
    "package_weight_g": 10,
    "shelf_life_days": 60,
    "recognition_label": "butter_454g",
    "icon": 3,
}


def test_list_products(client):
    body = client.get("/api/manager/products").json()
    assert len(body["products"]) == 9 and len(body["categories"]) == 4


def test_create_product_with_rule(client):
    r = client.post(
        "/api/manager/products",
        json={**NEW_PRODUCT, "low_stock_threshold": 1, "expiry_warning_days": 5},
    )
    assert r.status_code == 201 and r.json()["category"] == "Dairy"


def test_create_product_in_new_category(client):
    body = {**NEW_PRODUCT, "category_id": None, "new_category": "  Frozen  "}
    r = client.post("/api/manager/products", json=body)
    assert r.status_code == 201 and r.json()["category"] == "Frozen"
    # Naming an existing category (any case) reuses it.
    again = {**body, "name": "Ice", "recognition_label": "ice", "new_category": "frozen"}
    assert (
        client.post("/api/manager/products", json=again).json()["category_id"]
        == r.json()["category_id"]
    )


@pytest.mark.parametrize(
    ("changes", "status"),
    [
        ({"recognition_label": "milk_2l"}, 409),  # label taken
        ({"unit_weight_g": 10, "package_weight_g": 10}, 422),  # unit not heavier than package
        ({"category_id": 999}, 422),  # no such category
        ({"new_category": "Frozen"}, 422),  # both category and new category
        ({"category_id": None}, 422),  # neither
        ({"low_stock_threshold": 1}, 422),  # only one alert limit
        ({"recognition_label": "Has Spaces"}, 422),
        ({"name": "   "}, 422),
        ({"icon": 64}, 422),
    ],
)
def test_create_product_rejects(client, changes, status):
    assert (
        client.post("/api/manager/products", json={**NEW_PRODUCT, **changes}).status_code == status
    )


def test_update_product(client, db):
    milk = product_id(db, "Milk 2L")
    r = client.patch(f"/api/manager/products/{milk}", json={"name": "Milk 2L (2%)", "icon": None})
    assert r.status_code == 200 and r.json()["name"] == "Milk 2L (2%)" and r.json()["icon"] is None
    r = client.patch(f"/api/manager/products/{milk}", json={"new_category": "Beverages"})
    assert r.json()["category"] == "Beverages"


@pytest.mark.parametrize(
    ("pid", "body", "status"),
    [
        (1, {}, 422),
        (1, {"category_id": 1, "new_category": "X"}, 422),
        (1, {"package_weight_g": 5000}, 422),
        (1, {"recognition_label": "fresh_basil"}, 409),
        (999, {"name": "Ghost"}, 404),
    ],
)
def test_update_product_rejects(client, db, pid, body, status):
    if pid == 1:
        pid = product_id(db, "Cheddar Block 400g")
    assert client.patch(f"/api/manager/products/{pid}", json=body).status_code == status


def test_remove_product_with_stock_is_refused(client, db):
    milk = product_id(db, "Milk 2L")
    r = client.delete(f"/api/manager/products/{milk}")
    assert r.status_code == 409 and "6 items in stock" in r.json()["detail"]


def test_remove_archives_then_restores(client, db):
    salmon = product_id(db, "Salmon Fillet 500g")
    db.execute(
        "UPDATE stock_items SET status = 'removed', removed_at = now() "
        "WHERE product_id = %s AND status = 'in_stock'",
        (salmon,),
    )
    assert client.delete(f"/api/manager/products/{salmon}").json()["removed"] == "archived"
    assert all(p["product_id"] != salmon for p in client.get("/api/products").json())
    assert client.post(f"/api/manager/products/{salmon}/restore").json()["active"] is True


def test_remove_never_stocked_product_deletes_it(client):
    new = client.post("/api/manager/products", json=NEW_PRODUCT).json()["product_id"]
    assert client.delete(f"/api/manager/products/{new}").json()["removed"] == "deleted"
    assert client.delete(f"/api/manager/products/{new}").status_code == 404
    assert client.post(f"/api/manager/products/{new}/restore").status_code == 404
