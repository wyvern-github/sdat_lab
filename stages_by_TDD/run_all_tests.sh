#!/usr/bin/env bash
# Run the complete test suites of all four stages and regenerate every report.
set -uo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
overall=0
for stage in stage_one stage_two stage_three stage_four; do
    echo "=== $stage ==="
    bash "$SCRIPT_DIR/$stage/run_tests.sh" "$@" || overall=1
done
exit "$overall"
