import pytest

from coreldraw_mcp.units import from_points, to_points


def test_points_identity():
    assert to_points(10, "pt") == 10


def test_inches_to_points():
    assert to_points(1, "in") == 72


def test_mm_to_points():
    assert to_points(25.4, "mm") == pytest.approx(72.0)


def test_from_points_roundtrip():
    assert from_points(to_points(2, "cm"), "cm") == pytest.approx(2.0)


def test_unknown_unit_raises():
    with pytest.raises(ValueError):
        to_points(1, "furlong")
