# DECISIONS — 3dbe_lattice

Davidova rozhodnutí (D#) a odpovědi z otázkovače / chatu / Codexu.
Jedna řádka = jedno rozhodnutí; detail v `decisions/YYYY-MM-DD-*.md` když
má smysl ADR. Pořadí monotónní, nikdy přečíslovat.

| D# | Datum | Rozhodnutí | Kde | Zdroj |
|----|-------|------------|-----|-------|
| D1 | 2026-07-08 | Repackage single-file scriptu na plnohodnotnou Blender extension podle `3dbe_builder` pattern | folder layout, manifest, planning/ | session LATTICE 00 — Davidovo zadání "aktualizuj podle master planu, strukturu slozek, distribuci, registraci" |
| D2 | 2026-07-08 | `group: major` (ne mini collection) — srovnatelná složitost s `3dbe_graphs` (~450 LOC geo-nodes builderu, 5 pattern variant) | `master_plan/projects.yaml` | LATTICE 00 — Claude rozhodl v auto módu, David neprotestoval |
| D3 | 2026-07-08 | Blender 4.2+ extension format (`blender_manifest.toml`), ne legacy `bl_info`-only addon | `src/bl3dbe_lattice/blender_manifest.toml` | LATTICE 00 — soulad s `3dbe_builder` |
| D4 | 2026-07-08 | Verze `v0.4` → `0.4.0` (behavior parita se scriptem, žádný MAJOR bump) | `blender_manifest.toml`, `__init__.py`, `CHANGELOG.md` | LATTICE 00 — Claude v auto módu per SemVer §15 |
| D5 | 2026-07-08 | Node-group name `"3dbe Lattice"` **user-locked** — rename jen s MAJOR bumpem a migrací | `planning/HANDOFF.md`, `CLAUDE.md` | LATTICE 00 — prevence breakage uložených `.blend` |
| D6 | 2026-12-28 | Session LATTICE 00 se archivuje; commit + push všeho rozpracovaného z 2026-07-08 proběhne nyní | this session | chat — "chci zatim session archivovat" |
