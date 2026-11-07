# Remote Hanger

A two-piece, tape-mounted hanger for a hospital-recliner remote. A separate
snap-in bar gives a remote an open cradle to hang from, and the open top lets
the remote lift off without tools.

## Overview

The remote has an open J/S hook on its back: 25 mm wide, 60 mm long, with a
15-25 mm mouth and 2-4 mm material. The hanger mounts to the flat wooden side
rail of a single hospital bed using removable Command strips, so it needs no
screws, clamps, or bed modification.

The bracket is a 44 x 70 x 3 mm plate with two 3 mm arm fins projecting 38 mm
outward. The arms carry asymmetric U-seats that hold an O8 mm bar; the bar has
O9.5 mm end heads that stop it sliding through the seats. Splitting the hanger
into bracket plus bar avoids a 30 mm unsupported bridge: the bar prints on its
side and snaps into the seats from above after printing. The remote hook drops
over the bar into the open cradle and lifts straight off.

The design is intentionally low-filament for a very light remote. It is not
built to be sturdy; there are no strength ribs, thicker walls, or extra
gussets beyond the small seat buttress that keeps the snap lip attached.

## Key decisions

- Two parts, not one. A one-piece U cradle would need a 30 mm bridge or
  support. The separate bar prints cleanly and snaps in from above.
- One assembly frame for every part and test: x along the rail, y outward from
  the rail, z up. The plate back is y=0 and front y=3; the plate bottom is
  z=0 and top z=70. Tests never compute per-part offsets.
- Plate 44 x 70 x 3 mm, top corners R8, bottom corners R3, and a centered
  14 x 6 mm bottom notch with R2 top corners. The flat 30 x 50 mm tape pad is
  the back region z=6..56; it adds no geometry.
- Two arms, 3 mm thick, at x=15..18 and x=-18..-15, with YZ profile
  (y,z)=(2.8,22), (41,56), (41,66), (2.8,66). The 2.8 mm start buries 0.2 mm
  into the plate for a true union. The 41.7 deg underside stays under 45 deg,
  so the bracket prints without supports, and the side stops at x=+/-15 leave
  a 30 mm open channel.
- Bar is an O8 x 36.8 mm shaft centered at (y=35, z=56), with O9.5 x 1.5 mm
  heads at x=+/-18.95. The heads clear the arm outer faces by 0.2 mm and stop
  axial slide.
- Asymmetric U-seat cut: x=14.5..18.5, box y=30.8..38.4, z=52..67, plus a
  cylinder r=4.2 at (y=35, z=56). The 0.2 mm inboard clearance and 0.6 mm
  outboard snap interference put the flex on the outboard lip. Do not center
  this seat.
- Seat buttress: a small outboard wedge with its step at z=51 keeps the snap
  lip connected as one solid without changing the seat-cut dimensions.
- Print the bracket back-down with the arms up, no supports. Print the bar on
  its side or vertically with a brim. PETG is the default; PLA+ is acceptable.

## Golden numbers

Measured with the OCC kernel against the cached fused BREP solids in the
assembly frame.

| Quantity | Value |
|---|---|
| Bracket bbox | 44 x 41 x 70 mm |
| Bracket volume | 14.463 cm3 |
| Bar bbox | 39.4 x 9.5 x 9.5 mm |
| Bar volume | 2.042 cm3 |
| Total volume | 16.505 cm3 |
| Total mass, PLA (1.24 g/cm3) | 20.466 g |
| Total mass, PETG (1.27 g/cm3) | 20.961 g |
| Open channel width | 30 mm |
| Arm underside angle | 41.7 deg |
| Hook side clearance (25 mm hook to x=+/-15 stops) | 2.5 mm |
| Seat-bar diametral gap | 0.4 mm |
| Inboard bar clearance | 0.2 mm |
| Outboard snap interference | 0.6 mm |
| Tape pad | 30 x 50 mm at z=6..56 |

## Verification

Activate the shared environment and run the deterministic pytest suite:

```bash
source /home/ubuntu/workspace/.venv/bin/activate
python -m pytest active/remote-hanger/tests -q
```

The suite has 73 tests and runs in 0.13 s. It is tiered:

- Tier 1 (`tests/test_parameters.py`): 18 pure-arithmetic parameter invariants.
- Tier 2 (`tests/test_classifier.py`): a fixed 29-point oracle classified with
  `BRepClass3d_SolidClassifier` against the cached fused BREPs.
- Tier 3 (`tests/test_seat_fit.py`, `tests/test_lift_off.py`,
  `tests/test_printability.py`): sparse hook-envelope clearance at rest and
  after a +20 mm lift, side stops, seat fit, and single-solid/bbox/volume/
  overhang/filament guards.

If `base.py` geometry changes, rebuild the cached fused solids before testing:

```bash
source /home/ubuntu/workspace/.venv/bin/activate
python active/remote-hanger/scripts/rebuild_cache.py
python -m pytest active/remote-hanger/tests -q
```

The caches are `.cache/bracket_fused.brep` (one solid, 14.463 cm3) and
`.cache/bar.brep` (one solid, 2.042 cm3). Expected-cache volume gates are
13.8-14.8 cm3 for the bracket and 1.9-2.2 cm3 for the bar.

## Layout

- `base.py` — CadQuery model; parameters at the top, `bracket()`, `bar()`,
  exports in the `__main__` block.
- `tests/` — pytest verification suite and OCC classifier fixtures.
- `scripts/rebuild_cache.py` — regenerates the cached fused BREPs.
- `.cache/` — tracked fused BREP caches the probes load.
- `output/` — exported `bracket.step`, `bracket.stl`, `bar.step`, `bar.stl`.
- `docs/plans/` — phased plan and notes for this model.

## Hook envelope

The hook probe uses x=+/-12.5, bar centre (y,z)=(35,56), material thickness 4,
and bar radius 4. For mouth 15 and 25:

- Long leg: y=35+mouth/2+0.5 .. 35+mouth/2+4;
  z=56-60 .. 56+(mouth/2-4).
- Short tip: y=35-mouth/2-4 .. 35-mouth/2-0.5;
  z=56+(mouth/2-4) .. 56+10.
- Top curve: y=35-mouth/2+0.5 .. 35+mouth/2-0.5;
  z=56+4+0.5 .. 56+(mouth/2-4)+4.
- Bottom curve: same y as top curve;
  z=56-4-4-0.5 .. 56-4-0.5.

Every sampled envelope point must be OUT of the bracket and bar at rest and
after a +20 mm vertical lift.
