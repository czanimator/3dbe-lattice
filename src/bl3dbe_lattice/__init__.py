# 3dbe Lattice — Blender addon.
# Fills a container mesh with a parametric lattice (TPMS surfaces or Beam
# Grid SDF) driven by a single Geometry Nodes group. No mesh boolean —
# clipping is implicit in the SDF density combination.

bl_info = {
    "name": "3dbe Lattice",
    "author": "Yolk Studio",
    "version": (0, 4, 0),
    "blender": (4, 2, 0),
    "location": "View3D > Sidebar > 3DBE > 3dbe Lattice",
    "description": "TPMS + Beam Grid lattice fill via Geometry Nodes (SDF-based, no boolean).",
    "category": "Geometry Nodes",
}

import importlib

from . import constants
from . import nodes
from . import properties
from . import operators
from . import ui

for _m in (constants, nodes, properties, operators, ui):
    importlib.reload(_m)

_submodules = (properties, operators, ui)


def register():
    for m in _submodules:
        m.register()


def unregister():
    for m in reversed(_submodules):
        m.unregister()


if __name__ == "__main__":
    register()
