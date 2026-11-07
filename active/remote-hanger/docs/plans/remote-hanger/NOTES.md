# Notes

## Current state & deviations (READ FIRST)

- Current phase: phase 6 done; next is phase 7 (printability + full suite).
- Final bracket is verified: one solid, bbox x -22..22, y 0..41, z 0..70,
  volume 14.463 cm3. Final bar is one solid, bbox x -19.7..19.7,
  y 30.25..39.75, z 51.25..60.75, volume 2.042 cm3.
- `bracket()` and `bar()` return CadQuery Workplanes; use `.val()` for the
  Solid. `arm(side)` handles +1 (x 15..18) and -1 (x -18..-15).
  `useat_cut(side)` is the exact asymmetric keyhole; `_seat_buttress(side)`
  is a phase-3 reinforcement.
- Caches: `.cache/bracket_fused.brep` (1 solid, 14.463 cm3) and
  `.cache/bar.brep` (1 solid, 2.042 cm3), both written by
  `scripts/rebuild_cache.py` and verified to reload as one solid each.
- Deviation: the exact seat cut (box z=52..67) with the frozen arm profile
  severed the outboard snap lip into a separate solid. The arm underside
  passes 3.99 mm from the seat centre, inside the 4.2 mm seat radius, so the
  round cut breaks out the arm edge. Added `_seat_buttress(side)`, a small
  outboard wedge with its step at z=51 (below the bar bottom z=52), to keep
  the lip attached. The seat cut dimensions are unchanged. This changes the
  un-seated arm volume from 15.035 to 15.119 cm3; final bracket is 14.463.
- Deviation: bar bbox is 39.4 x 9.5 x 9.5, not 39.4 x 8 x 8, because the
  O9.5 heads exceed the O8 shaft in y/z. Keep the head diameter 9.5 checks.
- User reaffirmed: low filament and light remote, no sturdy requirement. Keep
  the total near ~16.5 cm3 / ~20.5 g; do not add strength ribs or thicken
  walls. The phase-3 seat buttress is only for single-solid connectivity.
- Exports: `output/bracket.step`, `output/bracket.stl`, `output/bar.step`,
  `output/bar.stl` written by `base.py` `export_parts()` in the `__main__`
  block (STL tolerance 0.1, angular 0.5).
- Tier 2: `tests/test_classifier.py` has the fixed oracle, 21 bracket + 8 bar
  points (29 tests), all green in ~0.05 s against the cached fused BREPs. No
  point needed investigation.
- Tier 1: `tests/test_parameters.py` has 18 pure-arithmetic tests, all green
  in ~0.04 s. `tests/conftest.py` loads the cached fused BREPs, exposes
  `Probe.contains()` (IN/ON occupied, `Perform(p,1e-3)`), and provides
  `bracket_probe`/`bar_probe` plus assembly-frame `bracket_contains`/
  `bar_contains`. Cache volume gates: bracket 13.8-14.8, bar 1.9-2.2 cm3.
- Added `TAPE_W=30`, `TAPE_L=50`, `TAPE_Z_MIN=6`, `TAPE_Z_MAX=56` to
  `base.py` so the tape-pad Tier 1 invariants derive from params. They add no
  geometry, so the caches are still valid.
- Tier 3: `tests/test_seat_fit.py` has `hook_points(mouth)` (four PLAN
  envelope bands, 3 samples along each band length at mid-thickness, both
  x=+/-12.5) and the rest-clearance test. `tests/test_lift_off.py` reuses it
  for the +20 mm lift plus four side-stop points and a 2.5 mm hook-clearance
  invariant. 9 tests, all pass; 24 sampled points per mouth per pose.
- Measured sparse clearances to the bar (radial, minus BAR_R): mouth 15 min
  2.000 mm at rest / 8.772 mm after lift; mouth 25 min 2.500 mm / 9.500 mm.
  No sampled envelope point is inside the bracket at rest or after lift.
- Known tight spot (reported, geometry unchanged): a dense corner probe of the
  mouth-15 short-tip lower-inboard corner (y=34.5, z=59.5) is 0.464 mm inside
  the O8 bar at rest; it clears after any lift. The sparse suite does not
  sample that band corner (it samples along each band's length), so all tests
  pass. Do not "fix" it in phase 6; flag it if the design is revisited.
- Gotchas that still matter: the U-seat neck is intentionally asymmetric
  (0.2 mm inboard clearance, 0.6 mm outboard snap interference); do not
  "centre" it. Plate outline is built in the `XZ` workplane with
  `extrude(-PLATE_T)`, which maps local (x,z) to assembly (x,z) and gives
  y 0..3. `plate().union(...)` replaces `.fuse(...)` (CadQuery 2.8 has no
  Workplane.fuse). Oracle point (0,-1,40) OUT confirms no raised back pad.

---

## Log

## 2026-11-06 — plan created
- Captured the lightweight revision and split the work into 9 phases.
- No model files exist yet; `active/remote-hanger/` was empty before this plan.

## 2026-11-06 — phase 1 executed
- Created `tests/`, `scripts/`, `.cache/`, `output/` and wrote `base.py` with
  final params plus `plate()`.
- Used `XZ` workplane + explicit `threePointArc` corners (no arc-direction
  guesswork); `extrude(-PLATE_T)` yields assembly y 0..3.
- Measured: 1 solid, bbox x -22..22, y 0..3, z 0..70, volume 8.899 cm3
  (matches the ~8.9 arithmetic estimate).
- Commit `c0778e2`.

## 2026-11-06 — phase 2 executed
- Added `arm(side)` (YZ profile, 3 mm x-extrusion, mirrored) and `bracket()`.
  The 2.8 mm y start overlaps the plate by 0.2 mm; union consumed it.
- Measured bracket: 1 solid, bbox x -22..22, y 0..41, z 0..70, volume
  15.035 cm3. Geometry chunk commit `ee4328d`.
- Deviation: CadQuery 2.8 has no `Workplane.fuse`; used `.union(...)`.
- Deviation: the plan's 9.5-11.0 cm3 acceptance is arithmetically wrong for
  the mandated profile (3.094 cm3 per arm). Rebaselined to the measured
  15.035 cm3 here and in `PLAN.md`; phase 3's 9.0-10.5 cm3 target is stale
  too and must be rebaselined after seats.

## 2026-11-06 — phase 3 executed
- Added `useat_cut(side)` with the exact asymmetric keyhole, `bar()`, and
  `_seat_buttress(side)`; wired all into `bracket()`.
- Added `scripts/rebuild_cache.py`; wrote and reload-verified
  `.cache/bracket_fused.brep` and `.cache/bar.brep`.
- Measured bracket: 1 solid, bbox x -22..22, y 0..41, z 0..70, volume
  14.463 cm3. Measured bar: 1 solid, bbox x -19.7..19.7, y 30.25..39.75,
  z 51.25..60.75, volume 2.042 cm3.
- Deviation: the exact box z=52..67 cut severs the outboard snap lip. The
  arm underside passes 3.99 mm from the seat centre vs a 4.2 mm seat radius,
  so the round cut breaks out the arm edge and the lip is only
  point-connected (3 solids). Added a small outboard buttress with a step at
  z=51 to join the lip; seat cut unchanged. Geometry/cache commit `4fd9456`.
- Deviation: phase-3 said bar bbox 39.4 x 8 x 8, but O9.5 heads make it
  39.4 x 9.5 x 9.5. Rebaselined here and in the phase file; PLAN already
  specifies O9.5 heads and phase 4/5 check head diameter 9.5.
- Effort note: diagnosing the lip disconnection (and testing buttress vs
  arm-offset options) took longer than the ~8 min estimate.

## 2026-11-06 — phase 4 executed
- Added `export_parts()` and called it from `base.py`'s `__main__`; wrote
  non-empty `output/bracket.step` (160,636 B), `output/bracket.stl`
  (17,884 B), `output/bar.step` (14,524 B), `output/bar.stl` (15,484 B).
- Added `tests/conftest.py` (cached BREP loader, `Probe`, assembly-frame
  `bracket_contains`/`bar_contains`, cache-volume gates) and
  `tests/test_parameters.py` (18 Tier 1 tests, all pass).
- Added tape pads constants to `base.py` so the tape/notch invariants derive
  from params; no geometry change, caches untouched.
- Deviation: the phase-4 shorthand was written against stale geometry, so
  several invariants were re-derived against current params: "28 >= 26" is
  the plate flat top width (`PLATE_W - 2*TOP_CORNER_R = 28`) vs the widest
  stated hook mouth plus 1 mm (26); "tape 30 <= 36" is `TAPE_W` vs the
  arm outboard span (`2*ARM_X_OUT = 36`); "56 <= 66" is `TAPE_Z_MAX` vs the
  arm top; "notch 6 <= 6" is `NOTCH_H <= TAPE_Z_MIN`. "seat-bar gap 0.4" is
  the diametral round-seat gap (`2*SEAT_R - 2*BAR_R`). "outboard lip 1.8"
  is the arm tip minus the round-seat far edge. All are documented in the
  test docstrings/assertions.
- Commits: `430a9d2` (exports + tape params), `b8c6ecd` (Tier 1 + conftest).

## 2026-11-06 — phase 5 executed
- Added `tests/test_classifier.py` with exactly the phase-file oracle: 21
  bracket + 8 bar fixed points, parametrized as `(point, expected)`.
- `python -m pytest active/remote-hanger/tests/test_classifier.py -q`:
  29 passed in 0.05 s. No failures, so no cache/probe investigation needed.
- Commit `446b7fa` (oracle).

## 2026-11-07 — phase 6 executed
- Added `tests/test_seat_fit.py` (`hook_points(mouth)` + rest clearance) and
  `tests/test_lift_off.py` (+20 mm lift, side stops, 2.5 mm clearance).
- Sampling: 3 points along each of the four PLAN bands at mid-thickness, at
  x=+/-12.5, so 24 points per mouth per pose (well under 200).
- `python -m pytest active/remote-hanger/tests -q`: 56 passed in 0.09 s
  (9 new, 0.07 s for the two new files).
- Measured sparse bar clearances: mouth 15 2.000/8.772 mm, mouth 25
  2.500/9.500 mm at rest/after lift. Bracket: no sampled hits.
- Reported, not fixed: the mouth-15 short-tip lower-inboard corner
  (y=34.5, z=59.5) sits 0.464 mm inside the bar at rest (clears after lift).
  The plan's formula puts the tip bottom at z=59.5 vs the bar surface
  z=59.969 at y=34.5. Sparse suite samples band lengths, not corners.
  Mouth 15 is the only affected case; mouth 25 clears.
- Deviation: phase-file todo says assert *every* envelope point OUT; the
  sparse suite asserts the sampled set (as the user asked). Corner caveat
  recorded above.
- Commit `c2d656d` (tests).
