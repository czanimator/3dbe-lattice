# 3dbe Lattice

Fill any container mesh with a parametric **lattice** — pick between TPMS
surfaces (Gyroid, Schwarz-P, Schwarz-D, Neovius) or a **Beam Grid** SDF — all
driven by a single Geometry Nodes group. No mesh booleans: clipping is
implicit in the SDF density combination.

**Compatibility:** Blender **4.2 LTS** and newer (extension format).
Verified on 4.2 and 5.1.

---

## Install

1. Download the latest zip:
   [`bl3dbe_lattice-latest.zip`](../bl3dbe_lattice-latest.zip)
   *(or grab a specific version from the [Releases](https://github.com/czanimator/3dbe-lattice/releases) page)*
2. In Blender: **Edit → Preferences → Add-ons → Install from disk…**
3. Pick the zip. The panel appears under **View3D → Sidebar (N) → 3DBE →
   3dbe Lattice**.

---

## Quickstart

1. Select any closed mesh (this becomes the *container*).
2. Open the **3DBE** sidebar tab.
3. Click **Apply to active mesh** — the Geometry Nodes modifier is added and
   the lattice appears inside the container.
4. Tweak on the modifier: `Pattern` (0=Gyroid, 1=Schwarz-P, 2=Schwarz-D,
   3=Neovius, 4=Beam Grid), `Cell size`, `Thickness`, `Flip output`, etc.

If no mesh is selected, use **Build node group only** — the "3dbe Lattice"
Geometry Nodes group is created and can be added manually as a modifier.

---

## Modifier inputs

| Input | What it does |
|---|---|
| `Pattern` | 0 Gyroid · 1 Schwarz-P · 2 Schwarz-D · 3 Neovius · 4 Beam Grid |
| `Cell size` | World-space period of the lattice cell |
| `Thickness` | Iso-value offset — larger = thicker walls / beams |
| `Flip output` | Invert the SDF (swap solid ↔ void) |
| `Voxel size` | Volume-to-mesh resolution (finer = slower + heavier) |
| `Smoothing` | Corrective smooth on the output mesh |
| `Padding` | Bounding-box padding, keeps the lattice from grazing the shell |

---

## How it works

```
container mesh
    │
    ├─ Bounding Box (padded)
    │       │
    │       └─► Volume Cube with chosen field SDF ─┐
    │                                              │
    └─► Geometry Proximity + Sample Normal ────────┤
                                                   │  MIN(field, mesh-inside)
                                                   ▼
                                          Volume to Mesh ─► Smooth ─► out
```

The container's inside is expressed as a signed-distance field (via
Geometry Proximity + normal sampling); the lattice is a separate SDF from
one of the TPMS/Beam functions. Combining them with `min()` clips the
lattice to the container without needing a mesh boolean.

---

## Development

- Source: `src/bl3dbe_lattice/`
- Build zip: `bash dev/build.sh` → `dist/bl3dbe_lattice-<version>.zip`
- Live-reload in Blender: run `dev/reload_in_blender.py` in the Text Editor.

See [`planning/ARCHITECTURE.md`](../planning/ARCHITECTURE.md) for the module
map and [`planning/HANDOFF.md`](../planning/HANDOFF.md) for release steps.

---

## License

GPL-3.0-or-later.
