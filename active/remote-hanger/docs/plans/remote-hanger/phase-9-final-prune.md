# Phase 9: Final verify + prune

## Estimated effort
~5 minutes / 4 todos. Hard cap ~10 minutes.

## Objective

Do the final clean verification, confirm the exports and README, then remove
the plan folder because all durable facts now live in the model README. Git
retains the completed plan history.

## Dependencies

- Requires phase 8 to be `done`.

## Responsibilities

Owns the final verification run, export check, and plan-folder deletion. Does
**not** move the model to `archive/` unless the user explicitly asks.

## Todos

- [ ] Run `python -m pytest active/remote-hanger/tests -q` and record the
      runtime and test count.
- [ ] Re-run `python active/remote-hanger/scripts/rebuild_cache.py` and
      confirm the printed volumes match the README.
- [ ] Confirm `output/bracket.step`, `output/bracket.stl`,
      `output/bar.step`, and `output/bar.stl` exist and are non-empty.
- [ ] Mark this phase `done`, delete
      `active/remote-hanger/docs/plans/remote-hanger/`, and commit the
      closing change.

## Acceptance criteria

- Full suite passes on the final tree.
- Cache volumes and README goldens match.
- All four exports exist and are non-empty.
- No plan files remain under `active/remote-hanger/docs/plans/`.
- Model stays under `active/remote-hanger/`.
