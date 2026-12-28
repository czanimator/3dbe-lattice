"""Dev helper — reload the addon from the source tree without re-installing.

Usage inside Blender:
    Scripting tab → Text Editor → Open this file → Run Script
    (or map to a keybind via Preferences → Keymap → Text)

What it does:
    - Adds ~/dev/3dbe_lattice/src to sys.path if missing.
    - Unregisters + reloads bl3dbe_lattice modules, then re-registers.
    - Prints the resulting bl_info version so you can confirm the swap.
"""

import importlib
import os
import sys

import bpy

REPO = os.path.expanduser("~/dev/3dbe_lattice")
SRC = os.path.join(REPO, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

PKG = "bl3dbe_lattice"

# Best-effort unregister an existing instance before reloading.
if PKG in sys.modules:
    try:
        sys.modules[PKG].unregister()
        print(f"[reload] unregistered old {PKG}")
    except Exception as e:
        print(f"[reload] unregister failed (harmless on cold load): {e}")
    for name in list(sys.modules):
        if name == PKG or name.startswith(PKG + "."):
            del sys.modules[name]

mod = importlib.import_module(PKG)
mod.register()
print(f"[reload] registered {PKG} v{mod.bl_info['version']}")
