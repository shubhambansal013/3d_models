"""Shared fixtures for the remote-hanger verification suite.

Single reference frame: the assembly frame (x along the rail, y outward from
the plate back at y=0, z up from the plate bottom at z=0). The cached fused
BREPs are stored in that frame, so probes take assembly-frame coordinates with
no per-test offsets.

Containment is exact OCC B-Rep classification (BRepClass3d_SolidClassifier)
against the cached fused solids.
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import base as rh  # noqa: E402

from OCP.BRep import BRep_Builder  # noqa: E402
from OCP.BRepClass3d import BRepClass3d_SolidClassifier  # noqa: E402
from OCP.BRepGProp import BRepGProp  # noqa: E402
from OCP.BRepTools import BRepTools  # noqa: E402
from OCP.GProp import GProp_GProps  # noqa: E402
from OCP.TopAbs import TopAbs_IN, TopAbs_ON, TopAbs_SOLID  # noqa: E402
from OCP.TopExp import TopExp_Explorer  # noqa: E402
from OCP.TopoDS import TopoDS, TopoDS_Shape  # noqa: E402

MODEL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE_DIR = os.path.join(MODEL_DIR, ".cache")
BRACKET_CACHE = os.path.join(CACHE_DIR, "bracket_fused.brep")
BAR_CACHE = os.path.join(CACHE_DIR, "bar.brep")

BRACKET_VOLUME_RANGE = (13.8, 14.8)
BAR_VOLUME_RANGE = (1.9, 2.2)


def _load_solids(path):
    shp = TopoDS_Shape()
    comp = TopoDS.Compound(shp)
    builder = BRep_Builder()
    builder.MakeCompound(comp)
    BRepTools.Read_s(comp, path, builder)
    explorer = TopExp_Explorer(comp, TopAbs_SOLID)
    solids = []
    while explorer.More():
        solids.append(explorer.Current())
        explorer.Next()
    return solids


def _solid_volume_cm3(solid):
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(solid, props)
    return props.Mass() / 1000.0


class Probe:
    """Exact point-in-part classification via OCC B-Rep on fused solids."""

    def __init__(self, solids):
        self.classifiers = [BRepClass3d_SolidClassifier(s) for s in solids]

    def contains(self, pts):
        from OCP.gp import gp_Pnt

        results = []
        for x, y, z in pts:
            p = gp_Pnt(float(x), float(y), float(z))
            hit = False
            for clf in self.classifiers:
                clf.Perform(p, 1e-3)
                if clf.State() in (TopAbs_IN, TopAbs_ON):
                    hit = True
                    break
            results.append(hit)
        return results


def _probe(path, label, volume_range, expected):
    solids = _load_solids(path)
    assert len(solids) == 1, f"{label} cache should be one fused solid"
    volume = _solid_volume_cm3(solids[0])
    lo, hi = volume_range
    assert lo < volume < hi, (
        f"{label} cache volume {volume:.3f} cm3 out of range {volume_range} "
        f"(expect ~{expected} cm3). Regenerate with "
        "python active/remote-hanger/scripts/rebuild_cache.py."
    )
    return Probe(solids)


@pytest.fixture(scope="session")
def bracket_solids():
    return _load_solids(BRACKET_CACHE)


@pytest.fixture(scope="session")
def bar_solids():
    return _load_solids(BAR_CACHE)


@pytest.fixture(scope="session")
def bracket_solid(bracket_solids):
    return bracket_solids[0]


@pytest.fixture(scope="session")
def bar_solid(bar_solids):
    return bar_solids[0]


@pytest.fixture(scope="session")
def bracket_probe():
    return _probe(BRACKET_CACHE, "bracket", BRACKET_VOLUME_RANGE, 14.46)


@pytest.fixture(scope="session")
def bar_probe():
    return _probe(BAR_CACHE, "bar", BAR_VOLUME_RANGE, 2.04)


@pytest.fixture(scope="session")
def bracket_contains(bracket_probe):
    """Assembly-frame containment: the cache is already in the assembly frame."""

    def f(pts):
        return bracket_probe.contains(pts)

    return f


@pytest.fixture(scope="session")
def bar_contains(bar_probe):
    """Assembly-frame containment: the cache is already in the assembly frame."""

    def f(pts):
        return bar_probe.contains(pts)

    return f
