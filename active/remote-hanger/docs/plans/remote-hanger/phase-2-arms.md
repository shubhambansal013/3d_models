# Phase 2: Arms

## Estimated effort
~5 minutes / 3 todos. Hard cap ~10 minutes.

## Objective

Add the two mirrored arms and fuse them into the plate. This phase freezes
the arm profile, underside angle, side-stop position, and bracket bbox before
the U-seats weaken the arms.

## Dependencies

- Requires phase 1 to be `done`.
- Read `PLAN.md` arm decision.

## Responsibilities

Owns `arm()` and `bracket()` without U-seats. Does **not** add seats, bar,
cache, tests, or exports.

## Todos

- [x] Add `arm(side)` for side `+1`/`-1`: profile
      `(y,z)=(2.8,22),(41,56),(41,66),(2.8,66)`, extruded x=15..18 (or
      mirrored). The 2.8 mm start must overlap the plate by 0.2 mm.
- [x] Add `bracket()` as `plate().union(arm(+1)).union(arm(-1))` (CadQuery
      2.8 Workplane has no `.fuse`); verify one solid, bbox 44 x 41 x 70,
      volume 15.035 cm3. The old 9.5-11.0 target was stale: one mandated
      profile arm is 3.094 cm3, so plate + two arms cannot be ~10.2 cm3.
- [x] Commit the arms and bracket.

## Acceptance criteria

- `bracket()` is one solid.
- Bbox x -22..22, y 0..41, z 0..70.
- Volume 15.035 cm3 (measured); the prior 9.5-11.0 target was an arithmetic
  error against the mandated profile. Phase 3 must rebaseline its final
  volume target the same way.
- Arm underside angle is 41.7 deg (check in phase 4 Tier 1).
