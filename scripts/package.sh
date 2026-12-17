#!/usr/bin/env sh
set -eu
if ! command -v python3 >/dev/null 2>&1; then
    echo "Install Python 3.9 or later to package the skill." >&2
    exit 1
fi
exec python3 "$(dirname "$0")/package.py"
