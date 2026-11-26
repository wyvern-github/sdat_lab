#!/usr/bin/env bash
# Create the virtual environment of every stage (pytest, coverage, reportlab;
# Stage Four additionally PyQt6). Safe to run repeatedly.
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
for stage in stage_one stage_two stage_three stage_four; do
    echo "=== $stage ==="
    bash "$SCRIPT_DIR/$stage/setup_venv.sh"
done
