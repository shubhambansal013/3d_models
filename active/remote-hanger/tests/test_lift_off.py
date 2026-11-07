"""Tier 3: straight +20 mm lift-off and side-stop checks (assembly frame).

The seated hook envelope is lifted vertically by 20 mm; every sampled point
must clear both parts. Side stops stay at x=+/-15, so the 25 mm-wide hook
(x=+/-12.5) keeps 2.5 mm of side clearance.
"""

import pytest

import base as rh
from test_seat_fit import (
    HOOK_HALF_W,
    MAX_POINTS_PER_POSE,
    _inside,
    hook_points,
)

LIFT_Z = 20.0

SIDE_STOP_POINTS = [
    ((15.1, 20, 40), True),
    ((-15.1, 20, 40), True),
    ((14.9, 20, 40), False),
    ((-14.9, 20, 40), False),
]


def lifted_points(mouth, dz=LIFT_Z):
    """Seated envelope shifted up by dz."""
    return [(x, y, z + dz) for x, y, z in hook_points(mouth)]


@pytest.mark.parametrize("mouth", [15, 25])
def test_hook_envelope_clears_after_lift(mouth, bracket_contains, bar_contains):
    points = lifted_points(mouth)
    assert len(points) <= MAX_POINTS_PER_POSE
    assert _inside(points, bracket_contains, bar_contains) == []


@pytest.mark.parametrize("point,expected", SIDE_STOP_POINTS)
def test_side_stops(point, expected, bracket_contains):
    assert bracket_contains([point])[0] is expected


def test_mouth_25_hook_keeps_2_5_mm_side_clearance():
    assert abs((rh.ARM_X_IN - HOOK_HALF_W) - 2.5) < 1e-9
