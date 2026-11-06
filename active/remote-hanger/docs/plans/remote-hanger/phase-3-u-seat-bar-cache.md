# Phase 3: U-seats + bar + cache

## Estimated effort
~8 minutes / 5 todos. Hard cap ~10 minutes.

## Objective

Cut the snap-in U-seats, build the separate bar, and generate the cached
fused BREPs the test suite will probe. This is the last geometry phase.

## Dependencies

- Requires phase 2 to be `done`.
- Read `PLAN.md` U-seat and bar decisions.

## Responsibilities

Owns `useat_cut()`, final `bracket()`, `bar()`, and
`scripts/rebuild_cache.py`. Does **not** add tests, exports, or README.

## Todos

- [x] Add `useat_cut(side)`: x=14.5..18.5, box y=30.8..38.4, z=52..67, plus
      a cylinder r=4.2 along x at (y=35,z=56). Cut both arms. Do not centre
      the neck: inboard wall y=30.8, outboard wall y=38.4.
- [x] Verify final `bracket()` is one solid, bbox 44 x 41 x 70, volume
      13.8-14.8 cm3 (measured 14.463).
- [x] Add `bar()`: O8 shaft length 36.8 along x, centred at (y=35,z=56);
      O9.5 x 1.5 heads at x=+/-18.95. Heads overlap the shaft by 0.2 mm so
      the result is one solid. Verify bbox 39.4 x 9.5 x 9.5, volume
      1.9-2.2 cm3 (measured 2.042).
- [x] Write `scripts/rebuild_cache.py` to write `.cache/bracket_fused.brep`
      and `.cache/bar.brep`; run it and record the printed volumes.
- [x] Commit geometry, cache script, and `.cache/*.brep` (the repo tracks
      fused-solid caches).

## Acceptance criteria

- `bracket()` and `bar()` are each one solid.
- Bracket volume 13.8-14.8 cm3; bar volume 1.9-2.2 cm3.
- Cache files exist and reload as one solid each.
- `python -m py_compile active/remote-hanger/base.py` passes.

## Deviations

- The exact box cut z=52..67 with the frozen arm profile severs the outboard
  snap lip into a separate solid: the arm's 41.7 deg underside passes 3.99 mm
  from the seat centre, inside the 4.2 mm seat radius, so the round cut breaks
  out the arm edge and the lip is only point-connected. Added
  `_seat_buttress(side)`, a small outboard wedge (step at z=51, below the bar
  bottom z=52) joining the lip to the arm. The U-seat cut itself is unchanged.
- Bar bbox is 39.4 x 9.5 x 9.5, not 39.4 x 8 x 8: the O9.5 heads necessarily
  exceed the O8 shaft in y/z. This matches the PLAN decision and the phase-4/5
  head-diameter checks.
