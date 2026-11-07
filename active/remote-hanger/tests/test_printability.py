"""Tier 3: printability guard for the remote hanger.

Checks single-solid integrity, minimum wall, overhang angle, bridge-free
open-top seats, envelope, and filament mass. Measurements come from the cached
fused BREPs in the assembly frame or from base.py parameters; no mesh tooling.
"""
import math

import pytest

import base as rh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps

MIN_WALL_MM = 0.8
MAX_BRIDGE_MM = 10.0
PLA_DENSITY = 1.24
PETG_DENSITY = 1.27
MAX_TOTAL_VOLUME_CM3 = 17.0
MAX_TOTAL_WEIGHT_G = 22.0


def _volume_cm3(solid):
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(solid, props)
    return props.Mass() / 1000.0


def _bbox_size(solid):
    bb = Bnd_Box()
    BRepBndLib.Add_s(solid, bb)
    xmin, ymin, zmin, xmax, ymax, zmax = bb.Get()
    return (xmax - xmin, ymax - ymin, zmax - zmin)


def test_bracket_is_one_solid(bracket_solids):
    assert len(bracket_solids) == 1


def test_bar_is_one_solid(bar_solids):
    assert len(bar_solids) == 1


def test_min_wall_at_least_0_8():
    outboard_lip = rh.ARM_PROFILE[1][0] - (rh.BAR_CENTER_Y + rh.SEAT_R)
    walls = {
        "plate": rh.PLATE_T,
        "arm": rh.ARM_T,
        "outboard lip": outboard_lip,
    }
    assert min(walls.values()) >= MIN_WALL_MM, walls
    assert abs(outboard_lip - 1.8) < 1e-9


def test_arm_underside_angle_under_45():
    (y0, z0), (y1, z1) = rh.ARM_PROFILE[0], rh.ARM_PROFILE[1]
    angle = math.degrees(math.atan2(z1 - z0, y1 - y0))
    assert angle <= 45.0


def test_u_seat_open_top_avoids_bridge():
    arm_top_z = rh.ARM_PROFILE[3][1]
    assert rh.U_SEAT_Z_MAX > arm_top_z
    assert 2 * rh.ARM_X_IN > MAX_BRIDGE_MM


@pytest.mark.parametrize("x", [16.5, -16.5])
def test_seat_open_above_arm_top(bracket_contains, x):
    arm_top_z = rh.ARM_PROFILE[3][1]
    point = (x, rh.BAR_CENTER_Y, arm_top_z + 0.5)
    assert bracket_contains([point])[0] is False


def test_bar_sits_in_open_channel(bracket_contains):
    point = (0, rh.BAR_CENTER_Y, rh.BAR_CENTER_Z)
    assert bracket_contains([point])[0] is False


def test_bracket_bbox(bracket_solid):
    sx, sy, sz = _bbox_size(bracket_solid)
    assert abs(sx - 44.0) < 0.01
    assert abs(sy - 41.0) < 0.01
    assert abs(sz - 70.0) < 0.01


def test_bar_bbox(bar_solid):
    sx, sy, sz = _bbox_size(bar_solid)
    assert abs(sx - 39.4) < 0.01
    assert abs(sy - 9.5) < 0.01
    assert abs(sz - 9.5) < 0.01


def test_bracket_volume(bracket_solid):
    assert 13.8 < _volume_cm3(bracket_solid) < 14.8


def test_bar_volume(bar_solid):
    assert 1.9 < _volume_cm3(bar_solid) < 2.2


def test_total_volume_under_17(bracket_solid, bar_solid):
    total = _volume_cm3(bracket_solid) + _volume_cm3(bar_solid)
    assert total < MAX_TOTAL_VOLUME_CM3


@pytest.mark.parametrize(
    "density,expected_g",
    [(PLA_DENSITY, 20.4), (PETG_DENSITY, 20.9)],
    ids=["PLA", "PETG"],
)
def test_total_weight_under_22(bracket_solid, bar_solid, density, expected_g):
    total = _volume_cm3(bracket_solid) + _volume_cm3(bar_solid)
    weight = total * density
    assert weight < MAX_TOTAL_WEIGHT_G
    assert abs(weight - expected_g) < 0.5
