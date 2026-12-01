"""Test setup: run the API against a throwaway PostgreSQL database.

The tests wipe and reseed the database before each test, so they never use the
development database. Start one with:

    docker run -d --name sf-test-db -p 5441:5432 \
        -e POSTGRES_DB=smart_fridge -e POSTGRES_USER=smart_fridge \
        -e POSTGRES_PASSWORD=smart_fridge postgres:17

and point TEST_DATABASE_URL at it (defaults to port 5441).
"""

import os
import sys
from pathlib import Path

import psycopg
import pytest

ROOT = Path(__file__).resolve().parents[2]
TEST_DATABASE_URL = os.environ.get(
    "TEST_DATABASE_URL",
    "postgresql://smart_fridge:smart_fridge@localhost:5441/smart_fridge",
)
# Set before the app imports db.py, which reads DATABASE_URL once.
os.environ["DATABASE_URL"] = TEST_DATABASE_URL
sys.path.insert(0, str(ROOT / "backend"))

from fastapi.testclient import TestClient  # noqa: E402

from main import app  # noqa: E402

SCHEMA = (ROOT / "db/init/01_schema.sql").read_text(encoding="utf-8")
SEED = (ROOT / "db/init/02_seed.sql").read_text(encoding="utf-8")
IMAGES = ROOT / "backend/mock_model/images"


@pytest.fixture(scope="session", autouse=True)
def schema():
    """Create the schema once, from the same script Docker Compose uses."""
    with psycopg.connect(TEST_DATABASE_URL, autocommit=True) as conn:
        conn.execute("DROP SCHEMA public CASCADE; CREATE SCHEMA public;")
        conn.execute(SCHEMA)


@pytest.fixture(autouse=True)
def seeded(schema):
    """Every test starts from the seed data."""
    with psycopg.connect(TEST_DATABASE_URL, autocommit=True) as conn:
        tables = conn.execute(
            "SELECT string_agg(quote_ident(tablename), ', ') "
            "FROM pg_tables WHERE schemaname = 'public'"
        ).fetchone()[0]
        conn.execute(f"TRUNCATE {tables} RESTART IDENTITY CASCADE")
        conn.execute(SEED)


@pytest.fixture
def db():
    with psycopg.connect(
        TEST_DATABASE_URL, autocommit=True, row_factory=psycopg.rows.dict_row
    ) as conn:
        yield conn


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


def image(name: str) -> bytes:
    return (IMAGES / name).read_bytes()


def row_id(db, fridge: str, label: str) -> int:
    return db.execute(
        "SELECT r.row_id FROM rows r JOIN fridges f USING (fridge_id) "
        "WHERE f.name = %s AND r.label = %s",
        (fridge, label),
    ).fetchone()["row_id"]


def product_id(db, name: str) -> int:
    return db.execute("SELECT product_id FROM products WHERE name = %s", (name,)).fetchone()[
        "product_id"
    ]
