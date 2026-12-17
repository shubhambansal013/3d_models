#!/usr/bin/env python3
"""Modular diya storage box, v5 (CadQuery).

v5 changes: no magnets, no lugs. The lid screws onto the base with a coarse
2-start thread (about one turn) and stops flush on a step, so the outside is
one smooth Ø75 cylinder. Seat keys and base notches removed.

Run:   pip install cadquery     (or: conda install -c conda-forge cadquery)
       python diya_box.py
Writes ./out/<part>.step and .stl (already in print orientation) plus
./out/assembly.step (coloured, with a dummy diya), and shows the assembly in
OCP CAD Viewer if `ocp_vscode` is installed. All dimensions in mm.
"""
import math
import os

import cadquery as cq

# ----------------------------------------------------------------- parameters
LAYER = 0.2

# Diya as measured
BELL_D, BELL_D5, BELL_NECK_D, BELL_H = 27.3, 19.0, 8.5, 15.0   # D5 = dia 5 mm up
BOWL_D, DIYA_H = 50.9, 33.0

# Largest diya the box is built for
BELL_MAX_D, BOWL_MAX_D, DIYA_MAX_H = 32.0, 61.0, 40.0

# Box
BOX_OD = 75.0                    # lid and lower base share this diameter
FLOOR, BASE_WALL, RIM_Z = 1.6, 1.6, 15.0
STEP_Z = 8.4                     # lid skirt lands here; seam line on the outside
FOOT_D, FOOT_T, FOOT_RECESS, FOOT_R = 9.6, 2.0, 0.8, 24.0
FOOT_ANGLES = (90.0, 210.0, 330.0)

# Lid
LID_WALL, LID_TOP_T, LID_HEADROOM = 1.2, 1.2, 1.6

# Lid thread (male on base rim, female in lid skirt)
LID_LEAD, LID_STARTS = 4.0, 2    # 2 starts, 2 mm between ridges: ~1 turn to close
LID_TH_DEPTH, LID_TH_CLR = 0.8, 0.3

# Lock ring thread (male on base boss, female in ring)
PITCH, TH_DEPTH, TH_CLR = 1.5, 0.6, 0.3
BOSS_BORE_R = BELL_MAX_D / 2 + 0.6
BOSS_WALL, BOSS_TOP_Z = 1.6, 7.8

# Seat (cone centres the bell; gentle 15 deg so the 0.6 mm edge sits on a face)
SEAT_CLR, SEAT_FLAT_T, SEAT_CONE_R0, SEAT_CONE_DEG = 0.35, 1.2, 12.0, 15.0

# Lock ring + gasket (gasket inner edge presses the bell where it is BELL_D5)
RING_WALL, RING_BOTTOM_GAP = 1.6, 1.0
CONTACT_H = 5.0
GASKET_ID, GASKET_OD, GASKET_T, GASKET_REBATE = BELL_D5, 30.0, 1.5, 0.8
LIP_ID, LIP_T = BELL_D5 + 1.0, 1.6

# Vents
MAKE_VENTS, MAKE_THREADS = True, True
VENT_TOP_HEX_R, VENT_TOP_MAX_R, VENT_TOP_RIB = 2.2, 30.0, 1.2
VENT_SIDE_HEX_R, VENT_SIDE_Z, VENT_SIDE_RIB = 1.6, (34.0, 43.0), 1.1

PLA_DENSITY = 1.24
OUT = "out"

# ----------------------------------------------------------------- derived
def qup(x):
    return round(math.ceil(x / LAYER - 1e-6) * LAYER, 3)

BOX_R = BOX_OD / 2
LID_ROOT_R = BOX_R - LID_WALL                 # inside of lid skirt
LID_CREST_R = LID_ROOT_R - LID_TH_DEPTH
RIM_CREST_R = LID_ROOT_R - LID_TH_CLR         # base rim thread crest
RIM_ROOT_R = LID_CREST_R - LID_TH_CLR         # base rim wall outside
RIM_IN_R = RIM_ROOT_R - BASE_WALL             # inside of base above the step
LOW_IN_R = BOX_R - BASE_WALL                  # inside of base below the step
CHAMFER_TOP = STEP_Z - BASE_WALL
CHAMFER_BOT = CHAMFER_TOP - (LOW_IN_R - RIM_IN_R)

T15 = math.tan(math.radians(SEAT_CONE_DEG))
SEAT_R = BOSS_BORE_R - SEAT_CLR
SEAT_CONE_R1 = SEAT_R - 0.35
SEAT_TOP0 = FLOOR + SEAT_FLAT_T
SEAT_CONE_TOP = SEAT_TOP0 + (SEAT_CONE_R1 - SEAT_CONE_R0) * T15
Z_BELL = SEAT_TOP0 + max(0.0, BELL_D / 2 - SEAT_CONE_R0) * T15

BOSS_ROOT_R = BOSS_BORE_R + BOSS_WALL
BOSS_CREST_R = BOSS_ROOT_R + TH_DEPTH
F_CREST_R = BOSS_ROOT_R + TH_CLR
F_ROOT_R = BOSS_CREST_R + TH_CLR
RING_R = F_ROOT_R + RING_WALL
GASKET_BOT = Z_BELL + CONTACT_H
GASKET_TOP = GASKET_BOT + GASKET_T
LIP_BOT = GASKET_TOP - GASKET_REBATE
LIP_TOP = GASKET_TOP + LIP_T
RING_BOT = FLOOR + RING_BOTTOM_GAP
REBATE_R = GASKET_OD / 2 + 0.2

LID_CEIL = qup(Z_BELL + DIYA_MAX_H + LID_HEADROOM)
LID_TOP = round(LID_CEIL + LID_TOP_T, 3)

LID_HALF = LID_LEAD / LID_STARTS / 2 - 0.1
RIM_TH_Z0 = STEP_Z + 0.6 + LID_HALF            # helix centre-line start on base
RIM_TH_H = RIM_Z - 0.3 - LID_HALF - RIM_TH_Z0
LID_TH_Z0 = STEP_Z + 0.3 + LID_HALF
LID_TH_H = RIM_TH_H + 1.5

# ----------------------------------------------------------------- helpers
def polar(r, a):
    return r * math.cos(math.radians(a)), r * math.sin(math.radians(a))

def cyl(r, h, z0=0.0, x=0.0, y=0.0):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(r).extrude(h)

def revolve(pts):
    """pts are (radius, z) pairs; revolved about the Z axis."""
    return cq.Workplane("XZ").polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))

def thread(r_base, r_tip, z0, height, lead, half, starts=1):
    """Helical 45-degree trapezoid ridge(s). r_base sits 0.1 inside the parent wall."""
    pts = [(r_base, -half), (r_tip, -0.1), (r_tip, 0.1), (r_base, half)]
    helix = cq.Wire.makeHelix(lead, height, r_base)
    one = cq.Workplane("XZ").polyline(pts).close().sweep(cq.Workplane(obj=helix), isFrenet=True)
    out = one
    for k in range(1, starts):
        out = out.union(one.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / starts))
    return out.translate((0, 0, z0))

def safe_union(a, b, what):
    try:
        return a.union(b)
    except Exception as e:  # OCCT boolean failures are rare but possible
        print(f"WARNING: {what} union failed ({e}); part exported without it")
        return a

def vol(wp):
    try:
        return wp.val().Volume()
    except Exception:
        return 0.0

def overlap(a, b):
    try:
        return a.val().intersect(b.val()).Volume()
    except Exception:
        return 0.0

def hexagon(cx, cy, r, start_deg):
    return [(cx + r * math.cos(math.radians(start_deg + 60 * i)),
             cy + r * math.sin(math.radians(start_deg + 60 * i))) for i in range(6)]

# ----------------------------------------------------------------- base
def make_base():
    b = revolve([(0, 0), (BOX_R, 0), (BOX_R, STEP_Z), (RIM_ROOT_R, STEP_Z), (RIM_ROOT_R, RIM_Z),
                 (RIM_IN_R, RIM_Z), (RIM_IN_R, CHAMFER_TOP), (LOW_IN_R, CHAMFER_BOT),
                 (LOW_IN_R, FLOOR), (0, FLOOR)])
    boss = cyl(BOSS_ROOT_R, BOSS_TOP_Z - FLOOR, FLOOR).cut(cyl(BOSS_BORE_R, BOSS_TOP_Z, FLOOR))
    b = b.union(boss)
    for a in FOOT_ANGLES:
        x, y = polar(FOOT_R, a)
        b = b.cut(cyl(FOOT_D / 2 + 0.2, FOOT_RECESS, 0, x, y))
    core = b
    if MAKE_THREADS:
        z0 = FLOOR + 0.9
        b = safe_union(b, thread(BOSS_ROOT_R - 0.1, BOSS_CREST_R, z0, BOSS_TOP_Z - 0.9 - z0,
                                 PITCH, PITCH / 2 - 0.03), "boss thread")
        b = safe_union(b, thread(RIM_ROOT_R - 0.1, RIM_CREST_R, RIM_TH_Z0, RIM_TH_H,
                                 LID_LEAD, LID_HALF, LID_STARTS), "rim thread")
    return b, core

# ----------------------------------------------------------------- seat
def make_seat():
    return revolve([(0, FLOOR), (SEAT_R, FLOOR), (SEAT_R, SEAT_CONE_TOP), (SEAT_CONE_R1, SEAT_CONE_TOP),
                    (SEAT_CONE_R0, SEAT_TOP0), (0, SEAT_TOP0)])

# ----------------------------------------------------------------- lock ring
def make_ring():
    r = revolve([(RING_R, RING_BOT), (RING_R, LIP_TOP), (LIP_ID / 2, LIP_TOP), (LIP_ID / 2, GASKET_TOP),
                 (REBATE_R, GASKET_TOP), (REBATE_R, LIP_BOT), (F_ROOT_R, LIP_BOT), (F_ROOT_R, RING_BOT)])
    core = r
    if MAKE_THREADS:
        z0 = RING_BOT + 0.9
        r = safe_union(r, thread(F_ROOT_R + 0.1, F_CREST_R, z0, LIP_BOT - 0.9 - z0,
                                 PITCH, PITCH / 2 - 0.03), "ring thread")
    return r, core

def make_gasket():
    return cyl(GASKET_OD / 2, GASKET_T, GASKET_BOT).cut(cyl(GASKET_ID / 2, GASKET_T, GASKET_BOT))

# ----------------------------------------------------------------- lid
def make_lid():
    lid = revolve([(LID_ROOT_R, STEP_Z), (BOX_R, STEP_Z), (BOX_R, LID_TOP), (0, LID_TOP),
                   (0, LID_CEIL), (LID_ROOT_R, LID_CEIL)])
    core = lid
    if MAKE_THREADS:
        lid = safe_union(lid, thread(LID_ROOT_R + 0.1, LID_CREST_R, LID_TH_Z0, LID_TH_H,
                                     LID_LEAD, LID_HALF, LID_STARTS), "lid thread")
    if MAKE_VENTS:
        tools = []
        r = VENT_TOP_HEX_R
        dx = 2 * r * math.cos(math.radians(30)) + VENT_TOP_RIB
        dy = dx * math.sin(math.radians(60))
        n = int(VENT_TOP_MAX_R / dy) + 2
        pts = [(i * dx + (dx / 2 if j % 2 else 0), j * dy)
               for j in range(-n, n + 1) for i in range(-n, n + 1)]
        pts = [p for p in pts if math.hypot(*p) + r < VENT_TOP_MAX_R]
        tools.append(cq.Workplane("XY").workplane(offset=LID_CEIL - 0.5)
                     .pushPoints(pts).polygon(6, 2 * r).extrude(LID_TOP_T + 1).val())
        r = VENT_SIDE_HEX_R
        w = 2 * r * math.cos(math.radians(30))
        step = math.degrees((w + VENT_SIDE_RIB) / BOX_R)
        dz = 1.5 * r + VENT_SIDE_RIB * 0.87
        z, row = VENT_SIDE_Z[0] + r, 0
        while z + r <= VENT_SIDE_Z[1]:
            proto = (cq.Workplane("YZ").workplane(offset=LID_ROOT_R - 0.5)
                     .polyline(hexagon(0, z, r, 90)).close().extrude(LID_WALL + 1))
            ang = (step / 2) * (row % 2)
            while ang < 360 - 1e-6:
                tools.append(proto.rotate((0, 0, 0), (0, 0, 1), ang).val())
                ang += step
            z += dz
            row += 1
        vents = cq.Workplane(obj=cq.Compound.makeCompound(tools))
        lid = lid.cut(vents)
        core = core.cut(vents)
    return lid, core

# ----------------------------------------------------------------- small parts
def make_foot():
    return cyl(FOOT_D / 2, FOOT_T)

def make_dummy_diya():
    rb, r5, rn = BELL_D / 2, BELL_D5 / 2, BELL_NECK_D / 2
    bell = revolve([(0, 0), (rb, 0), (rb, 0.6), ((rb + r5) / 2 - 0.5, 2.5), (r5, 5.0),
                    (r5 - (r5 - rn) * 0.45, 8.0), (rn + (r5 - rn) * 0.18, 11.0), (rn, BELL_H), (0, BELL_H)])
    R, hb = BOWL_D / 2, DIYA_H - BELL_H
    bowl = revolve([(0, 0), (rn, 0), (rn + 0.75, 1.6), (14, 2.2), (R - 2.45, 6), (R, hb), (R - 1.85, hb),
                    (R - 4.45, 9.5), (12, 7.2), (0, 7.2)]).translate((0, 0, BELL_H))
    return bell.union(bowl).translate((0, 0, Z_BELL))

# ----------------------------------------------------------------- viewer
VIEW_COLORS = {"base": "#5b7fa6", "seat": "#e07b39", "lock_ring": "#3f9a68", "gasket": "#2b2b2b",
               "lid": "#9aa3ad", "diya_dummy": "#d4ad33"}
VIEW_ALPHAS = {"lid": 0.35}

def show_in_viewer(**parts):
    """Show the assembled parts in OCP CAD Viewer (VS Code extension / standalone)."""
    try:
        from ocp_vscode import show
    except ImportError:
        print("ocp_vscode not installed (pip install ocp_vscode); skipping viewer")
        return
    try:
        show(*parts.values(), names=list(parts),
             colors=[VIEW_COLORS.get(n, "#cccccc") for n in parts],
             alphas=[VIEW_ALPHAS.get(n, 1.0) for n in parts])
    except Exception as e:  # viewer not running, port busy, etc.
        print(f"OCP CAD Viewer not reachable ({e}); open it and re-run to view")

# ----------------------------------------------------------------- build + report
def to_print(wp, flip):
    if flip:
        wp = wp.rotate((0, 0, 0), (1, 0, 0), 180)
    bb = wp.val().BoundingBox()
    return wp.translate((0, 0, -bb.zmin))

def main():
    os.makedirs(OUT, exist_ok=True)
    print("Building parts (threads and vents can take ~30 s)...")
    base, base_core = make_base()
    seat = make_seat()
    ring, ring_core = make_ring()
    gasket = make_gasket()
    lid, lid_core = make_lid()
    diya = make_dummy_diya()

    parts = {  # name: (model, flip for printing, material)
        "base": (base, False, "PLA"), "seat": (seat, False, "PLA/PETG"),
        "lock_ring": (ring, True, "PLA"), "lid": (lid, True, "PLA"),
        "gasket": (gasket, False, "TPU"), "foot": (make_foot(), False, "TPU"),
    }
    total = 0.0
    print("\nPart                 grams(solid)  print orientation")
    for name, (wp, flip, mat) in parts.items():
        p = to_print(wp, flip)
        cq.exporters.export(p, os.path.join(OUT, name + ".stl"), tolerance=0.02, angularTolerance=0.1)
        cq.exporters.export(p, os.path.join(OUT, name + ".step"))
        g = vol(wp) / 1000 * PLA_DENSITY
        if mat.startswith("PLA"):
            total += g
        print(f"  {name:20s} {g:6.1f}       {'upside down' if flip else 'as modelled'} ({mat})")
    print(f"  PLA total (100% solid upper bound): {total:.1f} g")

    assy = cq.Assembly()
    col = lambda r, g, b, a=1.0: cq.Color(r, g, b, a)
    assy.add(base, name="base", color=col(.36, .5, .65))
    assy.add(seat, name="seat", color=col(.88, .48, .22))
    assy.add(ring, name="lock_ring", color=col(.25, .6, .41))
    assy.add(gasket, name="gasket", color=col(.15, .15, .15))
    assy.add(lid, name="lid", color=col(.6, .64, .68, .5))
    assy.add(diya, name="diya_dummy", color=col(.85, .68, .2))
    try:
        assy.export(os.path.join(OUT, "assembly.step"))
    except AttributeError:
        assy.save(os.path.join(OUT, "assembly.step"))

    def bell_r(h):
        pts = [(0, BELL_D / 2), (5, BELL_D5 / 2), (BELL_H, BELL_NECK_D / 2)]
        for (h0, r0), (h1, r1) in zip(pts, pts[1:]):
            if h <= h1:
                return r0 + (r1 - r0) * (h - h0) / (h1 - h0)
        return BELL_NECK_D / 2

    checks = [
        ("bowl max fits inside base rim (radial gap)", RIM_IN_R - BOWL_MAX_D / 2, 1.0),
        ("tallest diya under lid ceiling", LID_CEIL - (Z_BELL + DIYA_MAX_H), 1.0),
        ("bell max fits boss bore (radial gap)", BOSS_BORE_R - BELL_MAX_D / 2, 0.4),
        ("seat to boss bore clearance", BOSS_BORE_R - SEAT_R, 0.3),
        ("lock ring to base rim wall", RIM_IN_R - RING_R, 1.0),
        ("lip clears bell above gasket", LIP_ID / 2 - bell_r(GASKET_TOP - Z_BELL), 0.5),
        ("ring can move down before hitting floor/boss",
         min(RING_BOT - FLOOR, LIP_BOT - BOSS_TOP_Z), 0.8),
        ("ring thread engaged (mm) at normal height", BOSS_TOP_Z - RING_BOT, 3.0),
        ("lid thread length on base (mm)", RIM_TH_H + 2 * LID_HALF, 4.0),
        ("lid turns to close", RIM_TH_H / LID_LEAD, 0.75),
    ]
    print("\nClearance checks (value / minimum)")
    for label, v, mn in checks:
        print(f"  [{'OK ' if v >= mn else 'BAD'}] {label}: {v:.2f} / {mn}")

    print("\nInterference checks (should be ~0 mm^3; threads excluded)")
    for label, a, b in [("lid vs base", lid_core, base_core), ("ring vs base", ring_core, base_core),
                        ("seat vs base", seat, base_core), ("lid vs diya", lid_core, diya),
                        ("ring vs diya", ring_core, diya), ("seat vs diya", seat, diya)]:
        v = overlap(a, b)
        print(f"  [{'OK ' if v < 0.5 else 'BAD'}] {label}: {v:.2f}")
    print(f"  gasket squeeze on dummy bell (small is expected): {overlap(gasket, diya):.2f}")

    show_in_viewer(base=base, seat=seat, lock_ring=ring, gasket=gasket, lid=lid, diya_dummy=diya)

    print(f"""
Lid: screw on clockwise about {RIM_TH_H / LID_LEAD + 0.25:.1f} turn until the skirt stops on the base step.
Slicer: 0.2 mm layers, 3 walls, bottom shell >= {FLOOR} mm (base floor must be solid, oil tray).""")

if __name__ == "__main__":
    main()
