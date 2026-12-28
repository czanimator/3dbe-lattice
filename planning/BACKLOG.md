# Backlog — 3dbe Lattice

## P0 — next up (owner: LATTICE 01)

- [ ] Ověřit existenci `~/dev/master_plan/claude/scripts/blender-addon-check.py`
      (dev/build.sh ho volá; WARNING ok, ERROR zastaví build).
- [ ] `bash dev/build.sh` → vyrobit `dist/bl3dbe_lattice-0.4.0.zip`.
- [ ] Install-from-disk v čistém Blender 4.2 LTS profilu + Blender 5.1+ →
      N-panel **3DBE** → **Apply to active mesh** → ověřit, že modifier vznikne
      a `Pattern` cyklí přes všech 5 variant (Gyroid / Schwarz-P / Schwarz-D
      / Neovius / Beam Grid).
- [ ] `git tag v0.4.0 && git push --tags && gh release create v0.4.0
      dist/bl3dbe_lattice-0.4.0.zip --notes-file docs/CHANGELOG.md`.

## P1

- [ ] Preset dropdown on the modifier / a small preset panel (Fine / Medium
      / Coarse) that sets cell size + voxel size + smoothing together.
- [ ] Optional bundled `.blend` with a demo container mesh so
      "Apply to active mesh" has a working target after a fresh install.
- [ ] Screenshot / gif in `docs/README.md` (currently text-only).

## P2

- [ ] Extra patterns — Fischer-Koch S, Split-P (parameter-compatible with
      current TPMS switch).
- [ ] Modifier-level "randomize seed" input for slight noise on the field
      (breaks obvious tiling for hero shots).
- [ ] Bridge into `3dbe_builder` reveal pipeline: lattice as a
      material-preview stage.

## Icebox

- [ ] Interactive gizmo for cell size (probably wrong tradeoff — modifier
      inputs are already good enough).
- [ ] Multi-material lattice (thick beams different material than thin).
