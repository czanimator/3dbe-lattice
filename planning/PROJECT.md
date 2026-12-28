# 3dbe Lattice — Project

## Identity

Fill any container mesh with a **parametric lattice** — TPMS surfaces
(Gyroid / Schwarz-P / Schwarz-D / Neovius) or a **Beam Grid** — driven by
a single Geometry Nodes group. Clipping is implicit via SDF combination,
so no mesh boolean is needed.

## Why

- 3D-print / hero-render lattices in one modifier without babysitting a
  boolean stack.
- Pattern switch on a single dropdown → same rig, several looks.
- Ship as a self-contained Blender extension (4.2+), installable via zip.

## Users

- 3dbe internal (renders, hero shots).
- Blender users on BlenderMarket / Gumroad who want lattice fills
  without writing Geometry Nodes by hand.

## Anti-goals

- **Not** a general-purpose SDF playground — one node group, one job.
- **Not** a mesh boolean tool — the whole point is to skip that path.
- **Not** an interactive lattice editor — inputs on the modifier only.

## Success metric

- One-click "select mesh → click Apply → lattice inside" workflow works
  on a fresh Blender install.
- Toggle `Pattern` on the modifier and see 5 distinct looks with the
  same defaults.

## Related addons

- Sibling to `3dbe_builder`, `3dbe_graphs`, `3dbe_lamels`, `3dbe_cables`
  — all live under the shared **3DBE** N-panel tab.
- Potential bridge: consumed as a stage inside `3dbe_builder`'s reveal
  pipeline (lattice-as-material-preview).

## Lifecycle

`experimental` — code works, packaging is fresh (v0.4.0), no user testing
outside internal yet.
