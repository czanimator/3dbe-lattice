# SESSIONS — 3dbe_lattice

Registr sessions podle master_plan D97. Projekt slovem = **LATTICE**.
Formát názvu: `LATTICE NN · cíl (stav)`. Stav: `běží` · `čeká` · `vydáno` ·
`hotovo` · `archivovat`.

| NN | Název | Datum začátku | Stav | Výstupy |
|----|-------|---------------|------|---------|
| 00 | Repackage single-file → extension | 2026-07-08 | archivovat | folder layout, manifest, planning/, docs/, dev/build.sh, registrace v projects.yaml |

## Volná NN

Další tiket dostane NN = **01**.

## Pravidla (odkaz)

Název + stav mění hook `session-state` automaticky; `hotovo` / `vydáno` /
`archivovat` zapisuje vlastník ručně. Cizí session nepřejmenovávat.
Detail: master_plan/CLAUDE.md §"Jména sessions".
