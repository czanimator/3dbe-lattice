# Handoff — 3dbe Lattice

## Current state

- **Version:** 0.4.0 (manifest + `bl_info`, **žádný git tag ani release**)
- **Lifecycle:** experimental
- **Last session:** LATTICE 00 (2026-07-08 → archivováno 2026-12-28)
- **Next owner:** LATTICE 01 — P0 v `planning/BACKLOG.md`
- **Known blockers:** žádný kódový; smoke test v Blenderu zatím neproběhl

## Where things live

- **Source:** `src/bl3dbe_lattice/` (installable package)
- **Manifest (canonical version):** `src/bl3dbe_lattice/blender_manifest.toml`
- **Docs:** `docs/README.md` (user), `planning/ARCHITECTURE.md` (dev)
- **Build script:** `dev/build.sh`
- **Dev reload:** `dev/reload_in_blender.py`
- **Release history:** `dist/` (gitignored) + root
  `bl3dbe_lattice-latest.zip` alias.

## Build + release

1. Bump both:
   - `src/bl3dbe_lattice/blender_manifest.toml` → `version = "x.y.z"`
   - `src/bl3dbe_lattice/__init__.py` → `bl_info["version"] = (x, y, z)`
2. Add a section to `docs/CHANGELOG.md`.
3. `bash dev/build.sh` — writes `dist/bl3dbe_lattice-<ver>.zip` and refreshes
   the `bl3dbe_lattice-latest.zip` alias at the repo root.
4. Manual smoke test:
   - Fresh Blender profile → Preferences → Add-ons → Install from disk.
   - Pick a mesh → 3DBE sidebar → **Apply to active mesh** → verify the
     lattice appears and the modifier inputs work.
5. `git tag v<x.y.z> && git push --tags`
6. `gh release create v<x.y.z> dist/bl3dbe_lattice-<x.y.z>.zip
     --title "v<x.y.z>" --notes-file docs/CHANGELOG.md`

Pre-release (alpha/beta/rc) → add `--prerelease` to `gh release create`.

## Locked / do NOT change without David's OK

- Node group name `"3dbe Lattice"` — appears in user `.blend` files as the
  modifier's node-group reference; renaming would break saved files.
- Operator `bl_idname`s (`bl3dbe_lattice.build_group`,
  `bl3dbe_lattice.apply_to_active`) — same reason (keymaps, custom scripts
  might reference them).
- N-panel category `"3DBE"` — shared with all sibling 3dbe addons; keep
  identical.

## Related addons / bridges

- Family: `3dbe_blender` (see `master_plan/families/3dbe_blender.md`).
- Shares the `3DBE` sidebar tab with `3dbe_builder`, `3dbe_graphs`,
  `3dbe_lamels`, `3dbe_cables`, `3dbe_encoder`, etc.
- Potential bridge (not implemented): consumed as a preview stage in
  `3dbe_builder`'s reveal pipeline.

## Open questions

- Is `Beam Grid` pattern actually differentiated enough vs Gyroid at
  default cell size, or should it be dropped from the switch?
- Bundled demo `.blend` — worth the extra ~1 MB in the zip, or leave
  users to bring their own container?
