# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · SemVer 2.0.

## [0.4.0] — 2026-07-08

### Changed
- Repackaged as a proper Blender extension (`blender_manifest.toml`).
- Split the single-file script into a modular package under
  `src/bl3dbe_lattice/` — `constants`, `nodes`, `properties`, `operators`,
  `ui`.
- Added the standard **3DBE** N-panel entry with **Apply to active mesh**
  and **Build node group only** buttons.
- Added `dev/build.sh` (extension zip build) and
  `dev/reload_in_blender.py` (in-Blender dev reload).

### Kept
- Node-group construction, TPMS + Beam Grid patterns, SDF mask, Flip Output
  (unchanged from the v0.4 script — same behavior, now shipped as an
  installable addon).

## [0.3.0] — 2026-04-29
- Replaced Mesh Boolean with an SDF mask (implicit clipping).

## [0.2.0] — 2026-04-29
- Renamed to `3dbe_lattice`; added Pattern dropdown and Flip Output.

## [0.2.0-alpha] — 2026-04-29
- Initial commit — TPMS Lattice Fill v0.2a (as a standalone script).
