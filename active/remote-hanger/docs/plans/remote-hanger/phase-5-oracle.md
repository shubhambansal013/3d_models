# Phase 5: Classifier oracle

## Estimated effort
~6 minutes / 3 todos. Hard cap ~10 minutes.

## Objective

Add the fixed-point OCC classifier oracle. This is the gate: if it is red,
fix the probe or cache, not the design.

## Dependencies

- Requires phase 4 to be `done`.
- Read `PLAN.md` and the oracle point list below.

## Responsibilities

Owns `tests/test_classifier.py` only. Does **not** add functional seat or
printability tests.

## Todos

- [ ] Write `tests/test_classifier.py` with the bracket points:
      `(0,1.5,40) IN`, `(15,1.5,40) IN`, `(0,1.5,69.5) IN`,
      `(0,1.5,70.5) OUT`, `(0,-1,40) OUT`, `(0,1.5,3) OUT`,
      `(10,1.5,3) IN`, `(17,10,40) IN`, `(17,30,50) IN`,
      `(17,40,60) IN`, `(17,40,50) OUT`, `(17,41.5,60) OUT`,
      `(0,20,40) OUT`, `(0,30,50) OUT`, `(0,40,60) OUT`,
      `(17,35,61) OUT`, `(17,35,64) OUT`, `(17,29,56) IN`,
      `(17,40.5,56) IN`, `(15.1,20,40) IN`, `(14.9,20,40) OUT`.
- [ ] Add the bar points: `(0,35,59.5) IN`, `(0,35,60.5) OUT`,
      `(0,30.5,56) OUT`, `(0,39.5,56) OUT`, `(19.5,35,56) IN`,
      `(-19.5,35,56) IN`, `(20.0,35,56) OUT`, `(19.5,35,61) OUT`.
- [ ] Run `python -m pytest active/remote-hanger/tests/test_classifier.py -q`
      and commit. If a point fails, inspect the cache/probe first.

## Acceptance criteria

- Oracle passes with all points above.
- No dense grids or random points in this file.
- Failures are diagnosed as probe/cache issues unless the geometry clearly
  contradicts `PLAN.md`.
