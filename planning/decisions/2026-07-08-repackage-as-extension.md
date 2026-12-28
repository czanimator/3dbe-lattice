# 2026-07-08 — Repackage as Blender extension

## Context

Initial commits (`b4b3b3f` → `34a8903`) shipped `3dbe_lattice.py` as a
single script meant to be pasted into Blender's Text Editor. Header
docstring explicitly says "Will be packaged as a proper Blender addon in
a follow-up step". Not registered in `master_plan/projects.yaml`, no
planning/, no build script, no distribution artifact.

## Decision

Repackage as a Blender 4.2+ **extension** (`blender_manifest.toml`), using
the standard 3dbe addon layout established by `3dbe_builder`:

```
src/bl3dbe_lattice/{__init__, constants, nodes, properties, operators, ui}
+ blender_manifest.toml
```

- **`nodes.py`** keeps the pure builder (helpers + `build_group()` +
  `apply_to_active()`) unchanged in behavior — the same code that made
  v0.4 work, minus the script `main()` tail.
- **`operators.py`** wraps `nodes.build_group()` and
  `nodes.apply_to_active()` in two `Operator` classes.
- **`ui.py`** adds an N-panel entry under the shared **3DBE** tab.
- `properties.py` is a stub for future scene-level settings.
- `dev/build.sh` builds the extension zip via
  `blender --command extension build`.
- Registered in `master_plan/projects.yaml` under `family: 3dbe_blender`,
  `group: major`, `platform: blender-addon`.

## Version

Kept `0.4` from the last commit → SemVer'd to `0.4.0`. The `.py` script
behavior is preserved 1:1, so no `MAJOR` bump is warranted; the packaging
change lives in the same minor as the last user-visible release.

## Alternatives considered

- **Ship the raw script indefinitely.** Rejected — can't be installed
  from Preferences, can't tag GitHub releases, no upgrade path.
- **Legacy `bl_info`-only addon (no manifest).** Rejected — new addons on
  4.2+ default to the extension format; matches the sibling
  `3dbe_builder` and unlocks `blender --command extension build`.
- **`group: mini`** in the collection. Rejected — non-trivial builder
  (~450 LOC of geo-nodes construction, 5 pattern variants), warrants its
  own repo entry alongside `3dbe_graphs`.

## Consequences

- Root `3dbe_lattice.py` is removed — git history keeps the source, no
  parallel maintenance path.
- Anyone with an existing `.blend` that references the "3dbe Lattice"
  node group is unaffected — the group name is stable across the
  repackage.
