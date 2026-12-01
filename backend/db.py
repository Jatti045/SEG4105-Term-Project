"""PostgreSQL connection, one per request."""

import os
from collections.abc import Iterator

import psycopg
from psycopg import Connection, Cursor
from psycopg.rows import DictRow, dict_row

DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://smart_fridge:smart_fridge@localhost:5440/smart_fridge",
)

# A connection whose rows are dicts keyed by column name.
Db = Connection[DictRow]


def get_db() -> Iterator[Db]:
    """FastAPI dependency that yields a connection and closes it after the request."""
    with psycopg.connect(DATABASE_URL, row_factory=dict_row, autocommit=True) as conn:
        yield conn


def fetch_one(cursor: Cursor[DictRow]) -> DictRow:
    """The row from a query that always returns one: INSERT ... RETURNING, or an aggregate."""
    row = cursor.fetchone()
    if row is None:
        raise RuntimeError("Expected the query to return a row.")
    return row
