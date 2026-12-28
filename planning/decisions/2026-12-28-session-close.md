# 2026-12-28 — Session LATTICE 00 close + archivace

## Context

Session LATTICE 00 (`3dbe_lattice-7e9a04`) proběhla **2026-07-08**: repackage
single-file scriptu `3dbe_lattice.py` (v0.4, 524 LOC) na plnohodnotnou
Blender extension podle 3dbe_builder pattern + registrace v
`master_plan/projects.yaml`. Všechna práce zůstala **lokálně, necommitnutá
a nepushnutá** ~5 měsíců. Session znovu otevřená 2026-12-28 kvůli závěrečnému
zápisu a archivaci.

## Co bylo hotovo (2026-07-08)

| Vrstva | Výstup |
|---|---|
| Kód | `src/bl3dbe_lattice/{__init__,constants,nodes,properties,operators,ui}.py` + `blender_manifest.toml` |
| Dev | `dev/build.sh` (volá `blender-addon-check` + `extension build`), `dev/reload_in_blender.py` |
| Docs | `docs/README.md` (EN quickstart), `docs/CHANGELOG.md` (0.4.0 section) |
| Planning | `PROJECT.md`, `STATUS.md`, `ARCHITECTURE.md`, `BACKLOG.md`, `CONVENTIONS.md`, `HANDOFF.md`, ADR `2026-07-08-repackage-as-extension.md` |
| `.gitignore` | `/dist/`, `*.zip` přidáno |
| Starý script | `git rm 3dbe_lattice.py` (historie v gitu zůstává) |
| Registry | `master_plan/projects.yaml` → entry `3dbe_lattice` (family `3dbe_blender`, group `major`) |

## Co bylo přidáno dnes (2026-12-28)

- `CLAUDE.md` v rootu projektu (<200 řádků, odkazy na planning + blender-addon-workflow skill + layer rule).
- `planning/SESSIONS.md` — registr sessions (LATTICE NN, D97 konvence).
- `planning/DECISIONS.md` — Davidova rozhodnutí D1..D6.
- `planning/orchestration-log.md` — jedna řádka za dávku.
- Tento ADR.
- Update `STATUS.md`, `BACKLOG.md`, `HANDOFF.md` k dnešnímu datu.

## TODO na později (přenést do další session LATTICE 01)

**P0 — před prvním release:**
- Spustit `bash dev/build.sh` — ověřit, že `blender-addon-check.py` v master_plan/claude/scripts existuje a prochází, a že `blender --command extension build` vyrobí ZIP bez chyby.
- Smoke test v čisté Blender 4.2 profilu: Install from disk → `bl3dbe_lattice-latest.zip` → vybrat mesh → N-panel **3DBE** → **Apply to active mesh** → ověřit, že modifier `3dbe Lattice` vznikne a `Pattern` cyklí přes 5 variant (Gyroid / Schwarz-P / Schwarz-D / Neovius / Beam Grid).
- To samé v Blender 5.1.
- `git tag v0.4.0` + `gh release create v0.4.0 dist/bl3dbe_lattice-0.4.0.zip --notes-file docs/CHANGELOG.md`.

**P1:**
- Screenshot / gif do `docs/README.md` (dnes jen text).
- Preset dropdown na modifieru (Fine / Medium / Coarse) — vázané cell size + voxel size + smoothing.
- Volitelně bundled demo `.blend` s container meshem v `src/bl3dbe_lattice/assets/` (do manifestu + do `build.paths`).

**P2 / icebox:** viz `planning/BACKLOG.md`.

## Known risks

1. **`dev/build.sh` volá `~/dev/master_plan/claude/scripts/blender-addon-check.py`** — pokud na jiném stroji ten skript neexistuje, build pokračuje jen s WARNING. Zdroj ověřený (David 2026-11-30 „setup-health" + sync přes gitsync). Bez ověření existence a chování nelze slíbit že build na novém stroji projde.
2. **Pětiměsíční gap (2026-07-08 → 2026-12-28).** Blender se mezitím mohl posunout (např. 5.2+). Smoke test musí ověřit alespoň 4.2 LTS a aktuální stable.
3. **Žádná release zatím.** `v0.4.0` v manifestu i `bl_info` existuje, ale `git tag` + GitHub Release zatím ne.

## Alternatives considered (a zamítnuté)

- **Odložit archivaci, nejdřív smoke test.** Zamítnuto — David chce session archivovat teď; smoke test nevyžaduje tuto session, může proběhnout v LATTICE 01.
- **Rebuild planning šablonou `_planning-template/bootstrap.sh`.** Zamítnuto — planning z 2026-07-08 už odpovídá standardu, bootstrap by přepsal živé poznámky.

## Consequences

- Session archivována; kdokoliv (Claude, OpenClaw, Codex) může otevřít LATTICE 01 a mít kompletní brief v `CLAUDE.md` + `planning/HANDOFF.md`.
- Commit + push dnes = práce dosažitelná z druhého stroje (master_plan pravidlo "práce existuje až když je pushnutá").
