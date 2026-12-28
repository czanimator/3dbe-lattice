"""Blender operators for bl3dbe_lattice.

Two entry points wrap the pure builder in `nodes.py`:

* `bl3dbe_lattice.build_group` — (re)build the "3dbe Lattice" node group
  without touching any object. Idempotent.
* `bl3dbe_lattice.apply_to_active` — build the group, then attach it as a
  Geometry Nodes modifier on the active mesh (replacing any prior instance
  of the same name).
"""

import traceback

import bpy
from bpy.types import Operator

from .constants import GROUP_NAME, LOG_TAG
from . import nodes


class BL3DBE_LATTICE_OT_build_group(Operator):
    bl_idname = "bl3dbe_lattice.build_group"
    bl_label = "Build node group"
    bl_description = (
        "Create or rebuild the '3dbe Lattice' Geometry Nodes group. "
        "Does not attach it to any object."
    )
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        try:
            g = nodes.build_group()
        except Exception as e:
            traceback.print_exc()
            self.report({"ERROR"}, f"{type(e).__name__}: {e}")
            return {"CANCELLED"}
        self.report({"INFO"}, f"Built '{g.name}' ({len(g.nodes)} nodes).")
        print(f"{LOG_TAG} OK — node group built ({len(g.nodes)} nodes).")
        return {"FINISHED"}


class BL3DBE_LATTICE_OT_apply_to_active(Operator):
    bl_idname = "bl3dbe_lattice.apply_to_active"
    bl_label = "Apply to active mesh"
    bl_description = (
        "Build the '3dbe Lattice' node group and attach it as a Geometry "
        "Nodes modifier on the active mesh. Any prior modifier with the "
        "same name is replaced."
    )
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        obj = context.active_object
        return obj is not None and obj.type == "MESH"

    def execute(self, context):
        try:
            g = nodes.build_group()
            nodes.apply_to_active(g)
        except Exception as e:
            traceback.print_exc()
            self.report({"ERROR"}, f"{type(e).__name__}: {e}")
            return {"CANCELLED"}
        obj = context.active_object
        self.report({"INFO"}, f"'{GROUP_NAME}' applied to '{obj.name}'.")
        return {"FINISHED"}


classes = (
    BL3DBE_LATTICE_OT_build_group,
    BL3DBE_LATTICE_OT_apply_to_active,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
