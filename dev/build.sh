#!/usr/bin/env bash
# Build the installable extension zip from src/bl3dbe_lattice → dist/
# Usage:  BLENDER=/path/to/Blender ./dev/build.sh      (or edit the default below)
set -euo pipefail
cd "$(dirname "$0")/.."
# Known bpy traps (3D view lost after redraw_timer, buttons without text):
# skill blender-addon-code-quality 4.4 / 4.5. No zip with an error.
CHECK="$HOME/dev/master_plan/claude/scripts/blender-addon-check.py"
if [ -f "$CHECK" ]; then python3 "$CHECK" --errors . || exit 1
else echo "WARNING: blender-addon-check.py not found, check skipped" >&2; fi

BLENDER="${BLENDER:-/Users/davidhavel/Downloads/_BLENDERS/stable/blender-5.1.2-macos-arm64+stable.ec6e62d40fa9/Blender.app/Contents/MacOS/Blender}"

mkdir -p dist
"$BLENDER" --command extension build \
    --source-dir src/bl3dbe_lattice \
    --output-dir dist

# Copy latest build to a stable alias at the repo root (for quick "install latest").
LATEST_ZIP=$(ls -t dist/bl3dbe_lattice-*.zip | head -1)
cp "$LATEST_ZIP" "bl3dbe_lattice-latest.zip"

echo "Built: $LATEST_ZIP"
echo "Alias: bl3dbe_lattice-latest.zip"
ls -1 dist/*.zip
