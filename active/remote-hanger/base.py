"""
Remote hanger base model.

Two-piece tape-mounted hanger for a hospital-recliner remote. Assembly frame:
x along the bed rail, y outward from the rail (plate back y=0, front y=3), z up
(plate bottom z=0, top z=70). All dimensions in mm.

This module currently owns the plate only; arms, U-seats, bar, tests, cache,
and exports arrive in later plan phases.
"""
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

# Quarter-circle midpoint inset from a sharp 90-degree corner toward its centre.
_CORNER_K = 1.0 - 2.0 ** -0.5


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


if __name__ == "__main__":
    result = plate()
    solid = result.val()
    bb = solid.BoundingBox()
    print("solid count:", len(solid.Solids()))
    print(
        "bbox x {:.3f}..{:.3f}, y {:.3f}..{:.3f}, z {:.3f}..{:.3f}".format(
            bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax
        )
    )
    print("volume: {:.3f} cm3".format(solid.Volume() / 1000.0))
