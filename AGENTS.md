# CAD Models Repo

CadQuery mechanical-design repo. One folder per model.

## Layout

- `active/<model>/` — in-progress (WIP) models. All new work happens here.
- `archive/<model>/` — finished models. **Agents: ignore this folder** — archived
  models are done; read-only reference only. Don't re-verify or rework them.
- `docs/retros/` — dated work retrospectives and open action items.
- `requirements.txt` — shared deps (build123d, ocp-vscode, pytest).

Each model folder contains:

- `base.py` — the CadQuery model (parameters at the top, view modes at the bottom).
- `tests/` — deterministic pytest verification suite + assembly-frame OCC probes.
- `README.md` — self-contained design record: overview, key decisions, golden
  numbers (measured via the OCC kernel), verification instructions, layout.
- `scripts/`, `.cache/`, `output/` — cache-rebuild helper, tracked fused-solid
  caches, exported STEP/STL.

## Environment

```bash
source /home/ubuntu/workspace/.venv/bin/activate
python -m pytest <model>/tests -q
```

Run the suite on any change to a model.

## Verification discipline

- **pytest is the only trusted verification.** Never judge geometry by eye, by
  slicer, or by mesh tooling.
- Tiered suites: pure-arithmetic parameter invariants → **classifier oracle**
  (`BRepClass3d_SolidClassifier` against the cached fused BREP solids) →
  sparse assembly-frame integration (≤ ~200 pts/pose).
- **Oracle rule:** if the classifier test fails, the probe is wrong — fix the
  probe, not the design.
- Containment probing: use the OCC `BRepClass3d_SolidClassifier` only. Do **not**
  use trimesh / pymeshfix / manifold3d (all proven wrong for fused CadQuery
  solids; removed from the venv).
- Load the cached fused BREP solids in probes rather than re-fusing the assembly
  per point.
- Treat both `IN` and `ON` as occupied.
- One reference frame only: the assembly frame; tests never compute offsets
  themselves.
- Keep the suite fast (< ~60 s); don't fatten it with dense point clouds.

## Model lifecycle

- Start a new model under `active/<model>/`. Work incrementally with plans:
  phases live in `<model>/docs/plans/`; delete a plan folder once all its
  phases are done, but **distill must-keep facts into the model README first**
  (only pending plans remain).
- Record measured numbers and dates in the README — OCC-kernel measurements are
  the golden truth.
- When a model is finished: make the README self-contained (design, key
  decisions, golden numbers, verification, layout), prune dead plans, then move
  the folder to `archive/<model>/` and commit. Archived models are done.
