"""
Remote hanger base model.

Two-piece tape-mounted hanger for a hospital-recliner remote. Assembly frame:
x along the bed rail, y outward from the rail (plate back y=0, front y=3), z up
(plate bottom z=0, top z=70). All dimensions in mm.

The module builds the bracket (plate, arms, buttresses, U-seats) and the
separate bar, and exports both as STEP/STL from the __main__ block.
"""
import os

import cadquery as cq

# ============================================================
# Plate Dimensions (assembly frame, mm)
# ============================================================
PLATE_W = 44.0          # Plate width along x; x -22..22
PLATE_H = 70.0          # Plate height along z; z 0..70
PLATE_T = 3.0           # Plate thickness along y; y 0..3
TOP_CORNER_R = 8.0      # Top corner radius (z=70)
BOTTOM_CORNER_R = 3.0   # Bottom corner radius (z=0)
NOTCH_W = 14.0          # Bottom notch width along x (centered)
NOTCH_H = 6.0           # Bottom notch height along z
NOTCH_CORNER_R = 2.0    # Notch top corner radius

# ============================================================
# Tape Pad (flat back region; adds no geometry)
# ============================================================
TAPE_W = 30.0
TAPE_L = 50.0
TAPE_Z_MIN = 6.0
TAPE_Z_MAX = 56.0

# ============================================================
# Arm Dimensions (assembly frame, mm)
# ============================================================
ARM_T = 3.0             # Arm thickness along x; x 15..18 (mirrored -18..-15)
ARM_X_IN = 15.0         # Inboard arm face
ARM_X_OUT = 18.0        # Outboard arm face
ARM_PROFILE = ((2.8, 22.0), (41.0, 56.0), (41.0, 66.0), (2.8, 66.0))

# ============================================================
# U-seat Dimensions (assembly frame, mm)
# ============================================================
U_SEAT_X_IN = 14.5      # Inboard seat-cut face; x 14.5..18.5 (mirrored)
U_SEAT_X_OUT = 18.5     # Outboard seat-cut face
U_SEAT_Y_IN = 30.8      # Neck inboard wall (0.2 mm bar clearance)
U_SEAT_Y_OUT = 38.4     # Neck outboard wall (0.6 mm snap interference)
U_SEAT_Z_MIN = 52.0     # Bottom of seat-cut box
U_SEAT_Z_MAX = 67.0     # Top of seat-cut box
SEAT_R = 4.2            # Round seat radius
SEAT_BUTTRESS_Z = 51.0  # Top of the outboard seat buttress step

# ============================================================
# Bar Dimensions (assembly frame, mm)
# ============================================================
BAR_R = 4.0             # O8 shaft radius
BAR_LEN = 36.8          # Shaft length along x
BAR_CENTER_Y = 35.0     # Shaft/seat centre y
BAR_CENTER_Z = 56.0     # Shaft/seat centre z
HEAD_R = 4.75           # O9.5 head radius
HEAD_W = 1.5            # Head thickness along x
HEAD_OVERLAP = 0.2      # Head overlap into the shaft
HEAD_CENTER_X = 18.95   # Head centre x (outer face 19.7); inner face 18.2

# Quarter-circle midpoint inset from a sharp 90-degree corner toward its centre.
_CORNER_K = 1.0 - 2.0 ** -0.5

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def _plate_profile():
    """Plate outline on the XZ workplane (local x,z) with rounded corners."""
    half_w = PLATE_W / 2.0
    r_top = TOP_CORNER_R
    r_bot = BOTTOM_CORNER_R
    k = _CORNER_K
    return (
        cq.Workplane("XZ")
        .moveTo(-half_w + r_bot, 0)
        .lineTo(half_w - r_bot, 0)
        .threePointArc((half_w - k * r_bot, k * r_bot),
                       (half_w, r_bot))
        .lineTo(half_w, PLATE_H - r_top)
        .threePointArc((half_w - k * r_top, PLATE_H - k * r_top),
                       (half_w - r_top, PLATE_H))
        .lineTo(-half_w + r_top, PLATE_H)
        .threePointArc((-half_w + k * r_top, PLATE_H - k * r_top),
                       (-half_w, PLATE_H - r_top))
        .lineTo(-half_w, r_bot)
        .threePointArc((-half_w + k * r_bot, k * r_bot),
                       (-half_w + r_bot, 0))
        .close()
    )


def _notch_profile():
    """Bottom-notch cut outline on the XZ workplane, R2 top corners."""
    half_w = NOTCH_W / 2.0
    r = NOTCH_CORNER_R
    k = _CORNER_K
    return (
        cq.Workplane("XZ")
        .moveTo(-half_w, 0)
        .lineTo(-half_w, NOTCH_H - r)
        .threePointArc((-half_w + k * r, NOTCH_H - k * r),
                       (-half_w + r, NOTCH_H))
        .lineTo(half_w - r, NOTCH_H)
        .threePointArc((half_w - k * r, NOTCH_H - k * r),
                       (half_w, NOTCH_H - r))
        .lineTo(half_w, 0)
        .close()
    )


def plate():
    """Plate-only solid: 44 x 70 x 3 mm with rounded corners and a bottom notch."""
    solid = _plate_profile().extrude(-PLATE_T)
    notch = _notch_profile().extrude(-(PLATE_T + 2.0)).translate((0, -1.0, 0))
    return solid.cut(notch)


def _arm_profile():
    """Arm outline on the YZ workplane (local y,z)."""
    wp = cq.Workplane("YZ")
    y0, z0 = ARM_PROFILE[0]
    wp = wp.moveTo(y0, z0)
    for y, z in ARM_PROFILE[1:]:
        wp = wp.lineTo(y, z)
    return wp.close()


def arm(side):
    """One arm fin for side +1 (x 15..18) or -1 (x -18..-15)."""
    x0 = ARM_X_IN if side > 0 else -ARM_X_OUT
    return _arm_profile().extrude(ARM_T).translate((x0, 0, 0))


def useat_cut(side):
    """Asymmetric snap-in U-seat cut for side +1 (x 14.5..18.5) or -1."""
    x_out = U_SEAT_X_OUT if side > 0 else -U_SEAT_X_IN
    x_in = U_SEAT_X_IN if side > 0 else -U_SEAT_X_OUT
    box = (
        cq.Workplane("XY")
        .box(
            U_SEAT_X_OUT - U_SEAT_X_IN,
            U_SEAT_Y_OUT - U_SEAT_Y_IN,
            U_SEAT_Z_MAX - U_SEAT_Z_MIN,
        )
        .translate(
            (
                (x_in + x_out) / 2.0,
                (U_SEAT_Y_IN + U_SEAT_Y_OUT) / 2.0,
                (U_SEAT_Z_MIN + U_SEAT_Z_MAX) / 2.0,
            )
        )
    )
    seat = (
        cq.Workplane("YZ")
        .circle(SEAT_R)
        .extrude(U_SEAT_X_OUT - U_SEAT_X_IN)
        .translate((x_in, BAR_CENTER_Y, BAR_CENTER_Z))
    )
    return box.union(seat)


def _seat_buttress(side):
    """Outboard wedge under each seat that keeps the snap lip attached."""
    y_root, z_root = ARM_PROFILE[0]
    y_tip, z_tip = ARM_PROFILE[1]
    t = (SEAT_BUTTRESS_Z - z_root) / (z_tip - z_root)
    y_step = y_root + t * (y_tip - y_root)
    wp = (
        cq.Workplane("YZ")
        .moveTo(y_step, SEAT_BUTTRESS_Z)
        .lineTo(y_tip, SEAT_BUTTRESS_Z)
        .lineTo(y_tip, z_tip)
        .close()
    )
    x0 = ARM_X_IN if side > 0 else -ARM_X_OUT
    return wp.extrude(ARM_T).translate((x0, 0, 0))


def bracket():
    """Plate with arm fins, seat buttresses, and cut U-seats; 44 x 41 x 70 mm."""
    body = plate().union(arm(+1)).union(arm(-1))
    body = body.union(_seat_buttress(+1)).union(_seat_buttress(-1))
    return body.cut(useat_cut(+1)).cut(useat_cut(-1))


def bar():
    """O8 shaft with O9.5 end heads; 39.4 x 9.5 x 9.5 mm envelope."""
    shaft = (
        cq.Workplane("YZ")
        .circle(BAR_R)
        .extrude(BAR_LEN)
        .translate((-BAR_LEN / 2.0, BAR_CENTER_Y, BAR_CENTER_Z))
    )
    head_profile = cq.Workplane("YZ").circle(HEAD_R).extrude(HEAD_W)
    head_pos = head_profile.translate(
        (HEAD_CENTER_X - HEAD_W / 2.0, BAR_CENTER_Y, BAR_CENTER_Z)
    )
    head_neg = head_profile.translate(
        (-HEAD_CENTER_X - HEAD_W / 2.0, BAR_CENTER_Y, BAR_CENTER_Z)
    )
    return shaft.union(head_pos).union(head_neg)


def _report(name, result):
    solid = result.val()
    bb = solid.BoundingBox()
    print(f"{name}:")
    print("  solid count:", len(solid.Solids()))
    print(
        "  bbox x {:.3f}..{:.3f}, y {:.3f}..{:.3f}, z {:.3f}..{:.3f}".format(
            bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax
        )
    )
    print("  volume: {:.3f} cm3".format(solid.Volume() / 1000.0))


def export_parts():
    """Export the bracket and bar as STEP and STL into output/."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name, result in (("bracket", bracket()), ("bar", bar())):
        for suffix in ("step", "stl"):
            path = os.path.join(OUTPUT_DIR, f"{name}.{suffix}")
            cq.exporters.export(
                result, path, tolerance=0.1, angularTolerance=0.5
            )
            print(f"  wrote {path}")


if __name__ == "__main__":
    _report("bracket", bracket())
    _report("bar", bar())
    export_parts()
