# Conventions — 3dbe Lattice

## Language

- Code, docstrings, comments, UI labels, node names, docs: **English**.
- Planning docs (`planning/*.md`): CS or EN — internal.
- Commit messages: EN.

## Naming

| Thing | Format | Example |
|---|---|---|
| Repo / folder | `3dbe_lattice` | `~/dev/3dbe_lattice` |
| Python package | `bl3dbe_lattice` | `src/bl3dbe_lattice/` |
| Operator `bl_idname` | `bl3dbe_lattice.<action>` | `bl3dbe_lattice.build_group` |
| Operator class | `BL3DBE_LATTICE_OT_<action>` | `BL3DBE_LATTICE_OT_build_group` |
| Panel class | `VIEW3D_PT_bl3dbe_lattice_<section>` | `VIEW3D_PT_bl3dbe_lattice_main` |
| Node group | `3dbe Lattice` (with space) | shared constant `GROUP_NAME` |
| N-panel category | `3DBE` | shared across all 3dbe addons |

## Module boundaries

`nodes.py` is pure — it depends only on `bpy` and `constants`. It **must not**
import from `operators.py` or `ui.py`. Operators call `nodes`, UI calls
operators (via `bl_idname`).

## Version bumps

Follow SemVer + phase suffix (see
`~/.claude/skills/blender-addon-workflow.md` §15). Bump **all** of:

1. `blender_manifest.toml → version`
2. `__init__.py → bl_info["version"]` (tuple form)
3. `docs/CHANGELOG.md` (new dated section)
4. Git tag `v<x.y.z>`
5. Release zip filename in `dist/`

## Comments

Only where the *why* is non-obvious. No "what" comments — the code says
what. No block-narration of steps.
