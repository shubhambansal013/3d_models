# Phase 6: Seat fit + lift-off

## Estimated effort
~7 minutes / 4 todos. Hard cap ~10 minutes.

## Objective

Verify the stated J/S hook envelope clears the bracket and bar, and that the
remote can lift straight up off the bar. This is a sparse functional check,
not a full trajectory simulation.

## Dependencies

- Requires phase 5 to be `done`.
- Read `PLAN.md` hook envelope and U-seat decisions.

## Responsibilities

Owns `tests/test_seat_fit.py` and `tests/test_lift_off.py`. Does **not**
change geometry or add printability tests.

## Todos

- [x] Add a `hook_points(mouth)` helper in the test file using x=+/-12.5 and
      the four envelope bands from `PLAN.md` "Hook envelope": long leg,
      short tip, top curve, bottom curve. Use `hook_t=4`, `bar_r=4`,
      `bar_center=(35,56)`. Samples each band's four corners and centre.
- [x] Write `test_seat_fit.py` to assert every sampled mouth=15 and mouth=25
      envelope point is OUT of both the bracket and the bar.
- [x] Write `test_lift_off.py` to lift the same envelope by +20 mm in z and
      assert every point is still OUT of both parts; add the side-stop
      checks at x=+/-15.1 IN and x=+/-14.9 OUT.
- [x] Run both test files, record the measured clearances, and commit.

## Deviation

- The first sparse sampling missed band corners. A corner probe found the
  mouth-15 short-tip lower-inboard corner inside the bar. The cause was a
  probe-formula typo: the short-tip upper y bound was `bar_y - 0.5` instead
  of `bar_y - mouth/2 - 0.5`, making the 4 mm tip overlap the bar. Corrected
  the formula in `PLAN.md`, sampled all band corners plus centres, and added
  a direct short-tip-corner regression test. Geometry is unchanged.

## Acceptance criteria

- Both test files pass.
- Mouth 15 and 25 envelopes clear the bracket and bar at rest and after a
  20 mm vertical lift.
- Side stops are at x=+/-15; 25 mm hook has 2.5 mm side clearance.
- No dense grids; each pose stays under ~200 points.
