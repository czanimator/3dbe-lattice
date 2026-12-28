# Architecture — 3dbe Lattice

## Stack

- Blender 4.2+ **extension** (`blender_manifest.toml`, schema 1.0.0).
- Pure Python + `bpy` — no external deps, no bundled wheels.
- One Geometry Nodes group ("3dbe Lattice"), built from Python.

## Module map

```
src/bl3dbe_lattice/
├── __init__.py             bl_info + register()/unregister() + module reload
├── blender_manifest.toml   Extension manifest (4.2+ canonical version source)
├── constants.py            ADDON_ID, PREFIX, GROUP_NAME, LOG_TAG
├── nodes.py                Pure builder — helpers + build_group() + apply_to_active()
├── properties.py           Stub for future scene-level PropertyGroups
├── operators.py            bl3dbe_lattice.build_group + .apply_to_active
├── ui.py                   VIEW3D_PT_bl3dbe_lattice_main — "3DBE" N-panel
└── assets/                 Reserved (currently no bundled .blend)
```

## Layers

```
   ┌─────────────────────────────────────┐
   │  ui.py         (Panel, N-panel)     │  ← Blender UI
   ├─────────────────────────────────────┤
   │  operators.py  (Operator wrappers)  │  ← User intent → domain call
   ├─────────────────────────────────────┤
   │  nodes.py      (pure builder)       │  ← Pure geo-nodes construction
   ├─────────────────────────────────────┤
   │  constants.py  (names, IDs)         │  ← Shared literals
   └─────────────────────────────────────┘
```

Rule: **`nodes.py` never imports from `ui.py` or `operators.py`**. Operators
call into `nodes` only. UI calls into operators only (via `bl_idname`), not
into `nodes` directly.

## Data flow (runtime)

```
User clicks "Apply to active mesh" in N-panel
    │
    ▼  (bl3dbe_lattice.apply_to_active)
operators.BL3DBE_LATTICE_OT_apply_to_active.execute
    │
    ├─► nodes.build_group()   ── (re)creates the "3dbe Lattice" NodeGroup
    │
    └─► nodes.apply_to_active(g)
             │
             └─► bpy.context.active_object.modifiers.new(type=NODES)
                     .node_group = g
```

## Geo-nodes pipeline (inside `build_group`)

```
container mesh (Group Input)
   │
   ├─► Bounding Box (padded)
   │       │
   │       └─► Volume Cube  ─── field SDF (Pattern switch: TPMS/BeamGrid)
   │                            ─── thickness offset
   │                            ─── flip toggle
   │
   └─► Geometry Proximity + Sample Normal  → mesh-inside SDF
                                                     │
     MIN(lattice_field, mesh_inside)  ──────────────►│
                                                     ▼
                                       Volume to Mesh → Smooth → Group Output
```

## Registration surface

`__init__.py::register()` calls each submodule's `register()`, in order:

1. `properties.register()` — no-op today, kept for symmetry.
2. `operators.register()` — registers the two `Operator` classes.
3. `ui.register()` — registers the `Panel`.

`unregister()` reverses the order.

## Version canonical source

`blender_manifest.toml` (`version = "0.4.0"`). Mirrored in
`__init__.py::bl_info["version"] = (0, 4, 0)` — bump both when releasing
(see `HANDOFF.md`).
