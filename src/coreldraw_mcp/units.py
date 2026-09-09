"""Unit conversion helpers.

CorelDRAW's COM API takes coordinates and sizes in points. Tools accept a
``unit`` parameter so callers can work in whatever unit is convenient and
have it converted to points before reaching the COM layer.
"""

from __future__ import annotations

POINTS_PER_INCH = 72.0

_CONVERSIONS = {
    "pt": 1.0,
    "point": 1.0,
    "points": 1.0,
    "in": POINTS_PER_INCH,
    "inch": POINTS_PER_INCH,
    "inches": POINTS_PER_INCH,
    "mm": POINTS_PER_INCH / 25.4,
    "cm": POINTS_PER_INCH / 2.54,
    "px": POINTS_PER_INCH / 96.0,
}


def _factor(unit: str) -> float:
    key = unit.strip().lower()
    try:
        return _CONVERSIONS[key]
    except KeyError:
        raise ValueError(
            f"Unsupported unit '{unit}'. Supported units: {', '.join(sorted(_CONVERSIONS))}"
        ) from None


def to_points(value: float, unit: str = "pt") -> float:
    return value * _factor(unit)


def from_points(value: float, unit: str = "pt") -> float:
    return value / _factor(unit)
