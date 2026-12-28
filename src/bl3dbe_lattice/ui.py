"""N-panel UI for bl3dbe_lattice — lives in the shared "3DBE" sidebar tab."""

import bpy
from bpy.types import Panel

from .constants import GROUP_NAME


class VIEW3D_PT_bl3dbe_lattice_main(Panel):
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "3DBE"
    bl_label = "3dbe Lattice"

    def draw(self, context):
        layout = self.layout
        obj = context.active_object

        col = layout.column(align=True)
        col.operator(
            "bl3dbe_lattice.apply_to_active",
            text="Apply to active mesh",
            icon="MOD_MESHDEFORM",
        )
        col.operator(
            "bl3dbe_lattice.build_group",
            text="Build node group only",
            icon="NODETREE",
        )

        layout.separator()
        box = layout.box()
        box.label(text="Active:", icon="OBJECT_DATA")
        if obj is None:
            box.label(text="(no active object)")
        else:
            box.label(text=obj.name)
            if obj.type != "MESH":
                box.label(text="Not a mesh — Apply disabled.", icon="INFO")

        exists = GROUP_NAME in bpy.data.node_groups
        row = layout.row()
        row.label(
            text=f"Group: {'ready' if exists else 'not built'}",
            icon="CHECKMARK" if exists else "DOT",
        )


classes = (VIEW3D_PT_bl3dbe_lattice_main,)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
