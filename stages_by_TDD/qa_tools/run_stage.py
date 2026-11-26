"""Run one stage's test suite with coverage, MC/DC, and report generation.

Usage (from a stage directory, normally via that stage's ``run_tests.sh``):

    python -m qa_tools.run_stage --stage-id stage_one --title "Stage One" \
        [--no-pdf] [--min-statement 100] [--min-branch 100] [--min-mcdc 100] \
        [-- <extra pytest arguments>]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
import time
from pathlib import Path
from typing import List, Optional

import coverage
import pytest

from . import mcdc
from .index import write_index
from .model import ResultsPlugin
from .render_html import write_html
from .render_md import write_markdown
from .report import FileCoverage, ReportData


def _parse(argv: List[str]):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage-id", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--no-pdf", action="store_true")
    parser.add_argument("--min-statement", type=float, default=100.0)
    parser.add_argument("--min-branch", type=float, default=100.0)
    parser.add_argument("--min-mcdc", type=float, default=100.0)
    parser.add_argument("pytest_args", nargs="*")
    return parser.parse_args(argv)


def _collect_coverage(cov: coverage.Coverage, repo_root: Path, stage_dir: Path) -> List[FileCoverage]:
    with tempfile.TemporaryDirectory() as folder:
        output = Path(folder) / "coverage.json"
        cov.json_report(outfile=str(output), ignore_errors=True, pretty_print=False)
        payload = json.loads(output.read_text(encoding="utf-8"))
    files = []
    for name, entry in sorted(payload["files"].items()):
        path = Path(name)
        if not path.is_absolute():
            path = stage_dir / path
        summary = entry["summary"]
        files.append(
            FileCoverage(
                path=str(path.resolve().relative_to(repo_root.resolve())),
                statements=summary["num_statements"],
                covered_statements=summary["covered_lines"],
                missing_lines=list(entry["missing_lines"]),
                branches=summary.get("num_branches", 0),
                covered_branches=summary.get("covered_branches", 0),
                missing_branches=[tuple(item) for item in entry.get("missing_branches", [])],
            )
        )
    return files


def main(argv: Optional[List[str]] = None) -> int:
    args = _parse(sys.argv[1:] if argv is None else argv)
    stage_dir = Path.cwd().resolve()
    repo_root = Path(__file__).resolve().parents[1]
    sources = sorted(stage_dir.glob("*.py"))
    if str(stage_dir) not in sys.path:
        sys.path.insert(0, str(stage_dir))

    recorder = mcdc.install([source.stem for source in sources])
    cov = coverage.Coverage(
        branch=True,
        include=[str(source) for source in sources],
        data_file=None,
        config_file=False,
    )
    plugin = ResultsPlugin(repo_root, recorder)
    pytest_args = ["-p", "no:cacheprovider", "-v", "--tb=short"]
    pytest_args += args.pytest_args or ["tests"]

    started = time.monotonic()
    cov.start()
    try:
        exit_code = int(pytest.main(pytest_args, plugins=[plugin]))
    finally:
        cov.stop()
    duration = time.monotonic() - started
    mcdc.uninstall()

    if plugin.policy_violations or not plugin.groups:
        print("\nNo report was generated: test collection failed.", file=sys.stderr)
        return exit_code or 1

    data = ReportData(
        stage_id=args.stage_id,
        title=args.title,
        groups=plugin.groups,
        files=_collect_coverage(cov, repo_root, stage_dir),
        decisions=mcdc.analyse(recorder),
        thresholds={
            "statement": args.min_statement,
            "branch": args.min_branch,
            "MC/DC": args.min_mcdc,
        },
        duration=duration,
        pytest_exit_code=exit_code,
        root=repo_root,
    )

    out_dir = repo_root / "test_reports" / args.stage_id
    write_markdown(data, out_dir)
    html_path = write_html(data, out_dir / f"{args.stage_id}_test_report.html")
    paths = [out_dir / "README.md", html_path]
    if not args.no_pdf:
        from .render_pdf import write_pdf

        paths.append(write_pdf(data, out_dir / f"{args.stage_id}_test_report.pdf"))
    write_index(repo_root / "test_reports")

    counts = data.counts
    print(
        f"\n{args.title}: {data.verdict} - {counts['passed']}/{data.total} passed, "
        f"{counts['failed']} failed, {counts['error']} errors, {counts['skipped']} skipped"
    )
    print(
        f"Coverage: statement {data.statement_percent:.1f}%, branch "
        f"{data.branch_percent:.1f}%, MC/DC {data.mcdc_percent:.1f}% "
        f"({data.mcdc_covered}/{data.mcdc_conditions} conditions)"
    )
    for failure in data.coverage_gate_failures:
        print(f"Coverage gate failed: {failure}")
    for path in paths:
        print(f"Report: {os.path.relpath(path, repo_root)}")
    return 0 if exit_code == 0 and data.passed else (exit_code or 1)


if __name__ == "__main__":
    raise SystemExit(main())
