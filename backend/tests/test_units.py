"""Unit tests for pure helper functions (no database)."""

from datetime import date

import pytest

from manager import expiry_status, group_by_category, period_bounds, period_buckets
from readings import estimate_count
from recognition import InvalidImageError, recognize_image
from tests.conftest import image


@pytest.mark.parametrize(
    ("days_left", "warning", "expected"),
    [
        (-1, 2, "expired"),
        (0, 2, "expiring"),
        (2, 2, "expiring"),
        (3, 2, "fresh"),
        (0, 0, "expiring"),
    ],
)
def test_expiry_status(days_left, warning, expected):
    assert expiry_status(days_left, warning) == expected


@pytest.mark.parametrize(
    ("weight", "unit", "expected"),
    [
        (0, 2100, 0),  # empty
        (15, 2100, 0),  # scale noise
        (2100, 2100, 1),  # one full unit
        (2120, 2100, 1),  # one unit plus noise
        (4200, 2100, 2),  # two full units
        (2160, 2100, 2),  # one full plus a nearly empty opened one
        (4200 + 60, 2100, 3),  # two full plus an empty package: opened item still counts
    ],
)
def test_estimate_count(weight, unit, expected):
    assert estimate_count(weight, unit) == expected


@pytest.mark.parametrize(
    ("period", "anchor", "start", "end"),
    [
        ("day", date(2026, 3, 4), date(2026, 3, 4), date(2026, 3, 4)),
        ("week", date(2026, 3, 4), date(2026, 3, 2), date(2026, 3, 8)),  # Wed -> Mon..Sun
        ("month", date(2026, 2, 14), date(2026, 2, 1), date(2026, 2, 28)),
        ("month", date(2028, 2, 14), date(2028, 2, 1), date(2028, 2, 29)),  # leap year
        ("month", date(2026, 12, 31), date(2026, 12, 1), date(2026, 12, 31)),
        ("year", date(2026, 6, 1), date(2026, 1, 1), date(2026, 12, 31)),
    ],
)
def test_period_bounds(period, anchor, start, end):
    assert period_bounds(period, anchor) == (start, end)


def test_period_buckets():
    assert period_buckets("day", date(2026, 1, 1), date(2026, 1, 1)) == []
    week = period_buckets("week", date(2026, 3, 2), date(2026, 3, 8))
    assert len(week) == 7 and week[0] == (date(2026, 3, 2), date(2026, 3, 2))
    year = period_buckets("year", date(2026, 1, 1), date(2026, 12, 31))
    assert len(year) == 12 and year[1] == (date(2026, 2, 1), date(2026, 2, 28))


def test_group_by_category():
    rows = [
        {"category_id": 1, "category": "Dairy", "name": "Milk"},
        {"category_id": 2, "category": "Produce", "name": "Basil"},
        {"category_id": 1, "category": "Dairy", "name": "Yogurt"},
    ]
    groups = group_by_category(rows)
    assert [g["name"] for g in groups] == ["Dairy", "Produce"]
    assert [i["name"] for i in groups[0]["items"]] == ["Milk", "Yogurt"]


def test_recognize_known_sample():
    result = recognize_image(image("milk_2l.png"))
    assert result == {
        "recognized": True,
        "sample": "milk_2l.png",
        "label": "milk_2l",
        "confidence": 0.97,
    }


def test_recognize_unknown_png():
    png = image("milk_2l.png") + b"extra"
    assert recognize_image(png)["recognized"] is False


def test_recognize_rejects_non_png():
    with pytest.raises(InvalidImageError):
        recognize_image(b"GIF89a...")
