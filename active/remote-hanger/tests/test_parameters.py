"""Tier 1: pure-arithmetic parameter invariants. No CAD kernel, sub-ms.

Expected values derive from base.py parameters only; the params are the spec.
Where the plan states a requirement (hook mouth, tape pad, printable overhang),
that requirement is written as a literal in the assertion.
"""
import math

import base as rh


def test_channel_width_is_30():
    assert abs(2 * rh.ARM_X_IN - 30.0) < 1e-9
    assert abs((rh.ARM_X_OUT - rh.ARM_X_IN) - rh.ARM_T) < 1e-9


def test_bar_diameter_under_12():
    assert 2 * rh.BAR_R <= 12.0
    assert 2 * rh.HEAD_R <= 12.0


def test_plate_top_flat_covers_max_hook_mouth():
    flat_top = rh.PLATE_W - 2 * rh.TOP_CORNER_R
    assert flat_top >= 26.0


def test_arm_extends_2mm_past_bar():
    arm_tip_y = rh.ARM_PROFILE[1][0]
    bar_far_y = rh.BAR_CENTER_Y + rh.BAR_R
    assert abs((arm_tip_y - bar_far_y) - 2.0) < 1e-9


def test_arm_is_6mm_above_bar():
    bar_top_z = rh.BAR_CENTER_Z + rh.BAR_R
    arm_top_z = rh.ARM_PROFILE[3][1]
    assert abs((arm_top_z - bar_top_z) - 6.0) < 1e-9


def test_bar_top_below_arm_shoulder_below_arm_top():
    bar_top_z = rh.BAR_CENTER_Z + rh.BAR_R
    arm_shoulder_z = rh.ARM_PROFILE[2][1] - rh.ARM_T
    arm_top_z = rh.ARM_PROFILE[3][1]
    assert bar_top_z < arm_shoulder_z < arm_top_z
    assert abs(bar_top_z - 60.0) < 1e-9
    assert abs(arm_shoulder_z - 63.0) < 1e-9
    assert abs(arm_top_z - 66.0) < 1e-9


def test_seat_bar_diametral_gap_is_0_4():
    assert abs((2 * rh.SEAT_R - 2 * rh.BAR_R) - 0.4) < 1e-9


def test_outboard_snap_interference_is_0_6():
    bar_far_y = rh.BAR_CENTER_Y + rh.BAR_R
    assert abs((bar_far_y - rh.U_SEAT_Y_OUT) - 0.6) < 1e-9


def test_inboard_clearance_is_0_2():
    bar_near_y = rh.BAR_CENTER_Y - rh.BAR_R
    assert abs((bar_near_y - rh.U_SEAT_Y_IN) - 0.2) < 1e-9


def test_arm_and_plate_thickness_ratio():
    assert rh.ARM_T / rh.PLATE_T >= 0.8


def test_outboard_lip_is_1_8():
    arm_tip_y = rh.ARM_PROFILE[1][0]
    seat_far_y = rh.BAR_CENTER_Y + rh.SEAT_R
    assert abs((arm_tip_y - seat_far_y) - 1.8) < 1e-9


def test_tape_pad_fits_flat_back():
    assert rh.TAPE_W <= 2 * rh.ARM_X_OUT
    assert abs(2 * rh.ARM_X_OUT - 36.0) < 1e-9
    flat_band = rh.PLATE_H - rh.TOP_CORNER_R - rh.BOTTOM_CORNER_R
    assert rh.TAPE_L <= flat_band


def test_tape_top_below_arm_top():
    assert rh.TAPE_Z_MAX <= rh.ARM_PROFILE[3][1]


def test_notch_stays_below_tape_pad():
    assert rh.NOTCH_H <= rh.TAPE_Z_MIN


def test_arm_underside_angle_under_45():
    (y0, z0), (y1, z1) = rh.ARM_PROFILE[0], rh.ARM_PROFILE[1]
    angle = math.degrees(math.atan2(z1 - z0, y1 - y0))
    assert angle <= 45.0
    assert abs(angle - 41.7) < 0.1


def test_head_clears_arm_outer_face_by_0_2():
    head_inner_x = rh.HEAD_CENTER_X - rh.HEAD_W / 2
    assert abs((head_inner_x - rh.ARM_X_OUT) - 0.2) < 1e-9
    assert abs(rh.HEAD_OVERLAP - 0.2) < 1e-9


def test_bar_shaft_length_is_36_8():
    assert abs(rh.BAR_LEN - 36.8) < 1e-9


def test_head_diameter_and_bar_envelope():
    assert abs(2 * rh.HEAD_R - 9.5) < 1e-9
    assert abs(2 * (rh.HEAD_CENTER_X + rh.HEAD_W / 2) - 39.4) < 1e-9
