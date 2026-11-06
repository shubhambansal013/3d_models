"""Regenerate the cached fused solids the test suite probes.

Run after any geometry-affecting change to base.py:

    source /home/ubuntu/workspace/.venv/bin/activate
    python active/remote-hanger/scripts/rebuild_cache.py
    python -m pytest active/remote-hanger/tests -q

The contract (enforced by tests/conftest.py):
  - .cache/bracket_fused.brep -> 1 solid, ~14.46 cm3
  - .cache/bar.brep           -> 1 solid, ~2.04 cm3
"""
import os
import sys

MODEL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE_DIR = os.path.join(MODEL_DIR, ".cache")
sys.path.insert(0, MODEL_DIR)

import base as rh
from OCP.BRepTools import BRepTools


def _write(result, path):
    solid = result.val() if hasattr(result, "val") else result
    os.makedirs(CACHE_DIR, exist_ok=True)
    BRepTools.Write_s(solid.wrapped, path)
    print(
        f"  {path}: {sum(s.Volume() for s in solid.Solids()) / 1000.0:.3f} cm3, "
        f"{len(solid.Solids())} solid(s)"
    )


def main():
    print("Bracket: plate + arms + buttresses with cut U-seats ...")
    _write(rh.bracket(), os.path.join(CACHE_DIR, "bracket_fused.brep"))
    print("Bar: O8 shaft with O9.5 end heads ...")
    _write(rh.bar(), os.path.join(CACHE_DIR, "bar.brep"))


if __name__ == "__main__":
    main()
