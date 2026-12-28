"""Scene-level PropertyGroups for bl3dbe_lattice.

Currently the addon has no persistent scene state — everything lives on the
Geometry Nodes modifier's own inputs (see `nodes.py`). This module is kept as
a stub so the registration surface matches the standard 3dbe addon layout;
add PropertyGroups here when a UI-level setting shows up (e.g. default pattern
preset per scene).
"""

classes = ()


def register():
    import bpy
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    import bpy
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
