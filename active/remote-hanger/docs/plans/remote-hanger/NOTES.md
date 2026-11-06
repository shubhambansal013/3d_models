# Notes

## Current state & deviations (READ FIRST)

- Current phase: phase 2 (arms) in-progress.
- Plate-only geometry is frozen and verified: one solid, bbox x -22..22,
  y 0..3, z 0..70, volume 8.899 cm3. `plate()` in `base.py` returns a
  CadQuery Workplane; use `.val()` for the Solid.
- Volume target for the final bracket is stale: the mandated arm profile
  (root (2.8,22)) measures 3.094 cm3 per arm, so plate + two arms is ~15.0
  cm3 before seats, not the 9.6 cm3 in the plan arithmetic. The 41.7 deg
  underside angle confirms the z=22 root, so geometry wins over the old
  arithmetic. Later phases must re-baseline volume acceptance.
- Deviations from the written plan: the oracle point (0,-1,40) OUT confirms
  there is no raised back tape pad.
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
