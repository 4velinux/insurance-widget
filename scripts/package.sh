#!/usr/bin/env bash
# Rebuilds the uploadable skill file from the skill folder.
set -euo pipefail
cd "$(dirname "$0")/.."
root="$PWD"
rm -f dist/insurance-card-widget.zip
cd plugins/insurance-card-widget/skills
zip -qrX "$root/dist/insurance-card-widget.zip" insurance-card-widget
echo "Built dist/insurance-card-widget.zip"
