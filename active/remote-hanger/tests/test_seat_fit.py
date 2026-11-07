"""Tier 3: sparse hook-envelope clearance at rest (assembly frame).

The four bands come from PLAN.md "Hook envelope": long leg, short tip, top
curve, bottom curve. Each band is sampled at a few points along its length at
mid-thickness, at both hook sides (x=+/-12.5). Every sampled point must be
OUT of the bracket and the bar, counted with OCC BRepClass3d_SolidClassifier.
"""

import pytest

HOOK_HALF_W = 12.5
HOOK_T = 4.0
BAR_CENTER_Y = 35.0
BAR_CENTER_Z = 56.0
BAR_R = 4.0
MAX_POINTS_PER_POSE = 200


def _band_samples(y_range, z_range, along):
    """A few samples along a band's length at its mid-thickness."""
    y_lo, y_hi = y_range
    z_lo, z_hi = z_range
    if along == "z":
        y = (y_lo + y_hi) / 2.0
        return [(y, z_lo), (y, (z_lo + z_hi) / 2.0), (y, z_hi)]
    z = (z_lo + z_hi) / 2.0
    return [(y_lo, z), ((y_lo + y_hi) / 2.0, z), (y_hi, z)]


def hook_points(mouth):
    """Sparse hook-envelope points for a given mouth width, both sides."""
    half = mouth / 2.0
    yc, zc = BAR_CENTER_Y, BAR_CENTER_Z
    bands = (
        (
            (yc + half + 0.5, yc + half + HOOK_T),
            (zc - 60.0, zc + (half - HOOK_T)),
            "z",
        ),
        (
            (yc - half - HOOK_T, yc - 0.5),
            (zc + (half - HOOK_T), zc + 10.0),
            "z",
        ),
        (
            (yc - half + 0.5, yc + half - 0.5),
            (zc + HOOK_T + 0.5, zc + (half - HOOK_T) + HOOK_T),
            "y",
        ),
        (
            (yc - half + 0.5, yc + half - 0.5),
            (zc - HOOK_T - HOOK_T - 0.5, zc - HOOK_T - 0.5),
            "y",
        ),
    )
    points = []
    for y_range, z_range, along in bands:
        for y, z in _band_samples(y_range, z_range, along):
            for x in (HOOK_HALF_W, -HOOK_HALF_W):
                points.append((x, y, z))
    return points


def _inside(points, bracket_contains, bar_contains):
    bracket_hits = bracket_contains(points)
    bar_hits = bar_contains(points)
    return [
        point
        for point, in_bracket, in_bar in zip(points, bracket_hits, bar_hits)
        if in_bracket or in_bar
    ]


@pytest.mark.parametrize("mouth", [15, 25])
def test_hook_envelope_clears_at_rest(mouth, bracket_contains, bar_contains):
    points = hook_points(mouth)
    assert len(points) <= MAX_POINTS_PER_POSE
    assert _inside(points, bracket_contains, bar_contains) == []
