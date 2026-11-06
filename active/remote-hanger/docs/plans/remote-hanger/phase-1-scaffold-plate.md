# Phase 1: Scaffold + plate

## Estimated effort
~5 minutes / 4 todos. Hard cap ~10 minutes. If this phase would need more,
split it now (or mid-flight if you discover it during execution).

## Objective

Create the model skeleton and the plate-only geometry. This is its own phase
so the plate volume and bounding box are frozen before arms or cuts can hide
a mistake.

## Dependencies

- Requires phase 0 (plan) to be `done`.
- Read `PLAN.md` key decisions and the assembly frame.
- Reference: `archive/spotlight_base/base.py` for CadQuery/helper style.

## Responsibilities

Owns the directory layout, `base.py` parameters, and `plate()`.
Does **not** add arms, U-seats, bar, tests, cache, exports, or README.

## Todos

- [x] Create `tests/`, `scripts/`, `.cache/`, and `output/` under
      `active/remote-hanger/`.
- [x] Write `base.py` with all final params at the top and a `plate()`
      function. Plate is x -22..22, y 0..3, z 0..70; top corners R8, bottom
      corners R3; bottom notch 14 wide x 6 high with R2 top corners.
- [x] Add a temporary `if __name__ == "__main__":` print of solid count,
      bbox, and volume; run it and record the measured numbers.
- [x] Commit the scaffold and plate.

## Acceptance criteria

- `plate()` is one solid.
- Assembly-frame bbox is 44 x 70 x 3 mm (x -22..22, y 0..3, z 0..70).
- Volume is 8.5-9.5 cm3 (expected ~8.9).
- `python -m py_compile active/remote-hanger/base.py` passes.
