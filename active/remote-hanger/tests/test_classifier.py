"""Tier 2: fixed-point OCC classifier oracle in the assembly frame.

Each point below is a frozen expectation from the plan. The cached fused BREPs
are classified with BRepClass3d_SolidClassifier, with IN and ON both counted as
occupied. This is the gate: a failure means the probe or cache is wrong, not
the geometry.
"""
import pytest

BRACKET_POINTS = [
    ((0, 1.5, 40), True),
    ((15, 1.5, 40), True),
    ((0, 1.5, 69.5), True),
    ((0, 1.5, 70.5), False),
    ((0, -1, 40), False),
    ((0, 1.5, 3), False),
    ((10, 1.5, 3), True),
    ((17, 10, 40), True),
    ((17, 30, 50), True),
    ((17, 40, 60), True),
    ((17, 40, 50), False),
    ((17, 41.5, 60), False),
    ((0, 20, 40), False),
    ((0, 30, 50), False),
    ((0, 40, 60), False),
    ((17, 35, 61), False),
    ((17, 35, 64), False),
    ((17, 29, 56), True),
    ((17, 40.5, 56), True),
    ((15.1, 20, 40), True),
    ((14.9, 20, 40), False),
]

BAR_POINTS = [
    ((0, 35, 59.5), True),
    ((0, 35, 60.5), False),
    ((0, 30.5, 56), False),
    ((0, 39.5, 56), False),
    ((19.5, 35, 56), True),
    ((-19.5, 35, 56), True),
    ((20.0, 35, 56), False),
    ((19.5, 35, 61), False),
]


@pytest.mark.parametrize("point,expected", BRACKET_POINTS)
def test_bracket_oracle(bracket_contains, point, expected):
    assert bracket_contains([point])[0] is expected


@pytest.mark.parametrize("point,expected", BAR_POINTS)
def test_bar_oracle(bar_contains, point, expected):
    assert bar_contains([point])[0] is expected
