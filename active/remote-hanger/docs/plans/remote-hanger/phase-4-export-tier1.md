# Phase 4: Export + Tier 1

## Estimated effort
~7 minutes / 4 todos. Hard cap ~10 minutes.

## Objective

Export the two parts and add the pure-arithmetic Tier 1 suite. Tier 1 catches
parameter drift without loading the CAD kernel.

## Dependencies

- Requires phase 3 to be `done`.
- Read `PLAN.md` key decisions and the Tier 1 invariant list.

## Responsibilities

Owns `output/` exports, `tests/conftest.py` (loader/probe/frame only), and
`tests/test_parameters.py`. Does **not** add the oracle or functional tests.

## Todos

- [x] Add a `__main__` block that exports `output/bracket.step`,
      `output/bracket.stl`, `output/bar.step`, `output/bar.stl` with
      tolerance ~0.1 / angular ~0.5.
- [x] Write `tests/conftest.py` with OCC BREP loading, `Probe.contains()`
      (IN/ON occupied, `Perform(p,1e-3)`), `bracket_contains`, and
      `bar_contains` in the assembly frame. Cache-volume sanity ranges:
      bracket 13.8-14.8 cm3, bar 1.9-2.2 cm3.
- [x] Write `tests/test_parameters.py` with the invariants: channel width 30;
      bar diameter <= 12; 28 >= 26; 2 mm arm clearance; 6 mm arm above bar;
      60 < 63 < 66; seat-bar gap 0.4; outboard interference 0.6; inboard
      clearance 0.2; arm/plate thickness ratio >= 0.8; outboard lip 1.8;
      tape 30 <= 36; 56 <= 66; notch 6 <= 6; arm angle 41.7 <= 45; head gap
      0.2; bar length 36.8; head diameter 9.5.
- [x] Run `python -m pytest active/remote-hanger/tests/test_parameters.py -q`
      and commit the exports and Tier 1 suite.

## Acceptance criteria

- Both STEP/STL pairs exist and are non-empty.
- Tier 1 passes.
- `conftest.py` has no hard-coded per-test offsets; only assembly-frame
  transforms live there.
