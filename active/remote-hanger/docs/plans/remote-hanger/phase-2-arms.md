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

- [ ] Add `arm(side)` for side `+1`/`-1`: profile
      `(y,z)=(2.8,22),(41,56),(41,66),(2.8,66)`, extruded x=15..18 (or
      mirrored). The 2.8 mm start must overlap the plate by 0.2 mm.
- [ ] Add `bracket()` as `plate().fuse(arm(+1)).fuse(arm(-1))`; verify one
      solid, bbox 44 x 41 x 70, volume 9.5-11.0 cm3 (expected ~10.2).
- [ ] Commit the arms and bracket.

## Acceptance criteria

- `bracket()` is one solid.
- Bbox x -22..22, y 0..41, z 0..70.
- Volume 9.5-11.0 cm3.
- Arm underside angle is 41.7 deg (check in phase 4 Tier 1).
