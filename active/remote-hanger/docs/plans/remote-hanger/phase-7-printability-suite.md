# Phase 7: Printability + full suite

## Estimated effort
~6 minutes / 4 todos. Hard cap ~10 minutes.

## Objective

Add the printability guard and run the complete suite. This catches one-solid
regressions, thin walls, and unsupported overhangs before the README freezes
golden numbers.

## Dependencies

- Requires phase 6 to be `done`.
- Read `PLAN.md` print decisions.

## Responsibilities

Owns `tests/test_printability.py` and the full-suite run. Does **not** add
README or prune plans.

## Todos

- [x] Write `tests/test_printability.py`: assert bracket and bar are one
      solid each; min wall >= 0.8 mm; arm underside angle <= 45 deg; no
      unsupported bridge > 10 mm; bracket bbox 44 x 41 x 70; bar bbox
      39.4 x 9.5 x 9.5; bracket volume 13.8-14.8 cm3; bar volume 1.9-2.2 cm3.
- [x] Add a weight sanity check: PLA 1.24 g/cm3 and PETG 1.27 g/cm3, total
      volume under 17 cm3, weight under 22 g (expected ~20.4 g PLA / ~20.9 g
      PETG).
- [x] Run `python -m pytest active/remote-hanger/tests -q`; confirm under
      ~60 s and all tests green.
- [x] Commit the printability test and any fixture adjustments.

## Acceptance criteria

- Full suite passes.
- Suite runtime is under ~60 s.
- No trimesh/pymeshfix/manifold3d imports.
- Bracket prints back-down with arms up; bar prints on its side or upright.
