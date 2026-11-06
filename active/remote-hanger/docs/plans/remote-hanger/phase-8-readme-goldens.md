# Phase 8: README + goldens

## Estimated effort
~7 minutes / 4 todos. Hard cap ~10 minutes.

## Objective

Make the model self-contained: design record, key decisions, kernel-measured
golden numbers, print settings, and verification instructions. This is what
survives after the plan folder is pruned.

## Dependencies

- Requires phase 7 to be `done`.
- Read `PLAN.md` and the measured numbers in `NOTES.md`.

## Responsibilities

Owns `active/remote-hanger/README.md`. Does **not** change geometry or tests.

## Todos

- [ ] Write `README.md` overview: remote J-hook dimensions, tape mounting,
      two-part bracket + bar, open cradle, lift-off.
- [ ] Add a key-decisions section: two parts, assembly frame, 44 x 70 x 3
      plate, 3 mm arms, 8 mm bar, asymmetric snap seat, print orientation.
- [ ] Add a golden-numbers table measured with the OCC kernel: bracket/bar
      bbox, volumes, total volume, PLA/PETG weight, seat clearances, arm
      angle, channel width, hook mouth range, side clearance.
- [ ] Add verification commands and layout; commit the README.

## Acceptance criteria

- README is self-contained without the plan folder.
- All golden numbers match the cache/tests.
- Commands use `source /home/ubuntu/workspace/.venv/bin/activate` and
  `python -m pytest active/remote-hanger/tests -q`.
