"""Write the repository-level index of all stage test reports."""

from __future__ import annotations

import json
from pathlib import Path

STAGE_ORDER = ("stage_one", "stage_two", "stage_three", "stage_four")


def write_index(reports_dir: Path) -> Path:
    rows = []
    for stage_id in STAGE_ORDER:
        results = reports_dir / stage_id / "results.json"
        if not results.exists():
            continue
        item = json.loads(results.read_text(encoding="utf-8"))
        rows.append(
            f"| [{item['title']}]({stage_id}/README.md) | {item['verdict']} | "
            f"{item['passed']}/{item['tests']} | {item['failed'] + item['error']} | "
            f"{item['statement_coverage']:.1f}% | {item['branch_coverage']:.1f}% | "
            f"{item['mcdc_coverage']:.1f}% | {item['generated_at']} | "
            f"[HTML]({stage_id}/{stage_id}_test_report.html) / "
            f"[PDF]({stage_id}/{stage_id}_test_report.pdf) |"
        )
    text = "\n".join(
        [
            "# Test reports",
            "",
            "Generated automatically by each stage's `run_tests.sh`. Every run "
            "rewrites that stage's folder with Markdown reports (one per test "
            "group), an MC/DC analysis, and a single-file HTML and PDF report. "
            "Commit the folders to keep the evidence in the repository.",
            "",
            "| Stage | Result | Passed | Failed/errors | Statement | Branch | MC/DC | Generated | Full report |",
            "| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |",
            *rows,
            "",
        ]
    )
    path = reports_dir / "README.md"
    path.write_text(text, encoding="utf-8")
    return path
