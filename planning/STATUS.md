# Status — 3dbe Lattice

- **Version:** `0.4.0` (manifest + `bl_info`, žádný git tag zatím)
- **Lifecycle:** experimental
- **Last release:** *žádná — první tag `v0.4.0` je P0 pro LATTICE 01*
- **Last touch:** 2026-12-28 — session LATTICE 00 archivována, commit + push
  celé 2026-07-08 práce proběhl, přidán `CLAUDE.md`, `SESSIONS.md`,
  `DECISIONS.md`, `orchestration-log.md`, ADR `2026-12-28-session-close.md`.
- **Předchozí dotek:** 2026-07-08 — repackage single-file scriptu na
  Blender extension podle 3dbe_builder pattern (ADR `2026-07-08-repackage-as-extension`).

## Now

- Extension packaging hotové (`src/bl3dbe_lattice/`, `blender_manifest.toml`).
- 3DBE N-panel entry s **Apply to active mesh** a **Build node group only**.
- Registrováno v `master_plan/projects.yaml` (family `3dbe_blender`,
  group `major`).
- Session LATTICE 00 archivována; další tiket = LATTICE 01 (viz `SESSIONS.md`).

## Next (P0 — pro LATTICE 01)

- Ověřit, že `~/dev/master_plan/claude/scripts/blender-addon-check.py`
  skutečně existuje (dev/build.sh ho volá; na jiném stroji nemusí být).
- `bash dev/build.sh` → vyrobit `dist/bl3dbe_lattice-0.4.0.zip`.
- Smoke test: install-from-disk v čistém Blender 4.2 LTS profilu +
  Blender 5.1+ → N-panel 3DBE → **Apply to active mesh** → ověřit, že
  modifier vznikne a `Pattern` cyklí přes 5 variant.
- `git tag v0.4.0 && gh release create v0.4.0 …`.

## Blockers

- Žádné kódové. Smoke test si musí sednout David nebo si na něj udělat čas
  jiná session.
