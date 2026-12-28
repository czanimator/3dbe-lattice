# 3dbe_lattice — project rules

**Family:** `3dbe_blender` · **Group:** major · **Platform:** Blender extension (4.2+).
**Canonical:** TPMS + Beam Grid lattice fill (Geometry Nodes, SDF mask, no boolean).

## First reads

1. `planning/PROJECT.md` — what & why.
2. `planning/ARCHITECTURE.md` — module map, layer rule.
3. `planning/HANDOFF.md` — release checklist, locked items.
4. `planning/STATUS.md` — current state (today).

## Language

- Code, docstrings, comments, UI labels, node names, docs: **English**.
- Planning + decisions + session notes (`planning/*.md`): CS or EN — internal.
- Commit messages: EN.

Reference: `~/.claude/skills/blender-addon-workflow.md` §1.

## Layout invariants (do not break without ADR)

- Python package lives in `src/bl3dbe_lattice/` only. One module, one job
  (`constants`, `nodes`, `properties`, `operators`, `ui`). The pure builder
  (`nodes.py`) **must not** import from `operators` or `ui`.
- N-panel category = `"3DBE"` (shared across all 3dbe addons).
- Node-group name `"3dbe Lattice"` is **user-locked** — appears in saved
  `.blend` files. Never rename without a MAJOR bump + migration note.
- Operator `bl_idname`s (`bl3dbe_lattice.*`) are user-locked for the same
  reason (keymaps, custom scripts).
- Blender manifest (`src/bl3dbe_lattice/blender_manifest.toml`) is the
  canonical version source for 4.2+; `bl_info["version"]` mirrors it.

## Build / release

- `bash dev/build.sh` → runs `blender-addon-check` first, then
  `blender --command extension build` → `dist/bl3dbe_lattice-<ver>.zip` +
  root `bl3dbe_lattice-latest.zip` alias.
- Both are gitignored (`/dist/`, `*.zip`). Release via `gh release create`,
  not git tree.
- Full release checklist: `planning/HANDOFF.md`.

## Blender addon workflow

Load `~/.claude/skills/blender-addon-workflow.md` for every change here —
it holds the canonical layout, versioning rules (§15), and the 6-places-must-
match checklist. Reference implementation: `~/dev/3dbe_builder/`.

## Code architecture

- `~/.claude/skills/code-architecture-principles.md` applies.
- Three-layer rule: **UI → operators → builder**. Never short-circuit.
- New features go in their own module under `src/bl3dbe_lattice/`, not into
  the existing ones past ~400 LOC.

## Verification

- Behavioral correctness requires running the addon in Blender 4.2 and
  5.1+. A green `blender-addon-check` is **not** proof the addon works.
- Smoke test = fresh profile → Install from disk → pick a mesh → **Apply
  to active mesh** → verify the modifier appears and `Pattern` cycles
  through all 5 variants.

## Out of scope (anti-goals)

- General-purpose SDF playground.
- Mesh boolean tool.
- Interactive lattice editor (inputs live on the modifier).
