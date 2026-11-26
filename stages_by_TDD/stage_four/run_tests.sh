#!/usr/bin/env bash
# Single start script for this stage: runs every test with coverage and MC/DC
# measurement and writes the Markdown, HTML, and PDF reports to
# ../test_reports/stage_four/.
# Extra options: --no-pdf, --min-statement N, --min-branch N, --min-mcdc N,
# and "-- <pytest arguments>" to run a subset (coverage gates then need
# lower --min-* values).
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
cd "$SCRIPT_DIR"

if [[ ! -x ".venv/bin/python" ]]; then
    echo "Virtual environment not found. Run ./setup_venv.sh first." >&2
    exit 1
fi

if ! ".venv/bin/python" -c "import coverage, reportlab" 2>/dev/null; then
    echo "Test tooling missing. Run ./setup_venv.sh to install requirements.txt." >&2
    exit 1
fi

export QT_QPA_PLATFORM="${QT_QPA_PLATFORM:-offscreen}"
export PYTHONPATH="$REPO_ROOT${PYTHONPATH:+:$PYTHONPATH}"
exec ".venv/bin/python" -m qa_tools.run_stage --stage-id stage_four --title "Stage Four" "$@"
