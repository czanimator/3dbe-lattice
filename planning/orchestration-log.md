# Orchestration log — 3dbe_lattice

Jeden řádek = jedna dávková akce (autonomous-operation convention).

- 2026-07-08 · LATTICE 00 · Repackage single-file `3dbe_lattice.py` (524 LOC) → `src/bl3dbe_lattice/*` (6 modulů) + manifest + build.sh + reload helper + docs/README + CHANGELOG + planning (PROJECT, STATUS, ARCHITECTURE, BACKLOG, CONVENTIONS, HANDOFF, ADR 2026-07-08-repackage-as-extension) + registrace v `master_plan/projects.yaml` (group major). Ověřeno: syntax všech `.py` parsuje, manifest `build.paths` match se soubory. **Neověřeno:** build zip + install-from-disk v Blenderu (čeká na manuální smoke test). Commit + push neudělán.
- 2026-07-08 · hook `architecture-guard` · jeden advisory warning během zápisu (monolith pattern — reagoval na starý `3dbe_lattice.py` v rootu; po jeho `git rm` by už nevyskočil).
- 2026-12-28 · LATTICE 00 · Zapsán CLAUDE.md projektu, SESSIONS.md, DECISIONS.md, orchestration-log.md, ADR `2026-12-28-session-close.md`. Update STATUS.md / BACKLOG.md / HANDOFF.md. Commit + push + Atlas reindex + archivace session.
