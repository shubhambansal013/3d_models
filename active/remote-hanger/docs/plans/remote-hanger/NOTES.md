# Notes

## Current state & deviations (READ FIRST)

- Current phase: phase 2 done; next is phase 3 (U-seats + bar + cache).
- Bracket-with-arms is verified: one solid, bbox x -22..22, y 0..41,
  z 0..70, volume 15.035 cm3. `bracket()` returns a CadQuery Workplane;
  use `.val()` for the Solid. `arm(side)` handles +1 (x 15..18) and -1
  (x -18..-15).
- Volume targets are stale: the mandated arm profile (root (2.8,22))
  measures 3.094 cm3 per arm, so plate + two arms is 15.035 cm3, not the
  9.6 cm3 in the plan arithmetic. The 41.7 deg underside angle confirms the
  z=22 root, so geometry wins. Phase 3 must rebaseline its final bracket
  volume (expect roughly 14.1-14.3 cm3 after seat cuts, to be measured).
- Deviations from the written plan: `plate().union(...)` is used instead of
  `.fuse(...)` because CadQuery 2.8 Workplane has no `fuse`; the geometry is
  the same. The oracle point (0,-1,40) OUT confirms there is no raised back
  tape pad.
- Gotchas that still matter: the U-seat neck is intentionally asymmetric
  (0.2 mm inboard clearance, 0.6 mm outboard snap interference); do not
  "centre" it. Plate outline is built in the `XZ` workplane with
  `extrude(-PLATE_T)`, which maps local (x,z) to assembly (x,z) and gives
  y 0..3.
- Next up: execute phase 2, add the two arms at x=15..18 and x=-18..-15.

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
