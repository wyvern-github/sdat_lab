"""Report data structures shared by the Markdown, HTML, and PDF renderers."""

from __future__ import annotations

import platform
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

from .docstrings import COVERAGE_TYPES
from .mcdc import DecisionResult
from .model import TestGroup, coverage_type_counts, total_counts


@dataclass
class FileCoverage:
    path: str
    statements: int
    covered_statements: int
    missing_lines: List[int]
    branches: int
    covered_branches: int
    missing_branches: List[Tuple[int, int]]


@dataclass
class ReportData:
    stage_id: str
    title: str
    groups: List[TestGroup]
    files: List[FileCoverage]
    decisions: List[DecisionResult]
    thresholds: Dict[str, float]
    duration: float
    pytest_exit_code: int
    root: Path
    generated_at: str = field(
        default_factory=lambda: datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    )
    python_version: str = field(default_factory=lambda: sys.version.split()[0])
    platform_name: str = field(default_factory=lambda: platform.platform())
    git_revision: str = ""

    def __post_init__(self) -> None:
        if not self.git_revision:
            self.git_revision = _git_revision(self.root)

    # ---- test totals -------------------------------------------------
    @property
    def counts(self):
        return total_counts(self.groups)

    @property
    def total(self) -> int:
        return sum(self.counts.values())

    @property
    def function_count(self) -> int:
        return sum(len(group.tests) for group in self.groups)

    @property
    def coverage_types(self) -> Dict[str, Dict[str, int]]:
        return coverage_type_counts(self.groups)

    # ---- coverage totals ---------------------------------------------
    @property
    def statement_percent(self) -> float:
        return _percent(
            sum(f.covered_statements for f in self.files),
            sum(f.statements for f in self.files),
        )

    @property
    def branch_percent(self) -> float:
        return _percent(
            sum(f.covered_branches for f in self.files),
            sum(f.branches for f in self.files),
        )

    @property
    def mcdc_conditions(self) -> int:
        return sum(len(result.conditions) for result in self.decisions)

    @property
    def mcdc_covered(self) -> int:
        return sum(result.covered_count for result in self.decisions)

    @property
    def mcdc_percent(self) -> float:
        return _percent(self.mcdc_covered, self.mcdc_conditions)

    @property
    def coverage_gate_failures(self) -> List[str]:
        failures = []
        for name, value in (
            ("statement", self.statement_percent),
            ("branch", self.branch_percent),
            ("MC/DC", self.mcdc_percent),
        ):
            minimum = self.thresholds.get(name, 0.0)
            if value + 1e-9 < minimum:
                failures.append(
                    f"{name} coverage {value:.1f}% is below the required {minimum:.1f}%"
                )
        return failures

    @property
    def passed(self) -> bool:
        counts = self.counts
        return (
            self.total > 0
            and counts["failed"] == 0
            and counts["error"] == 0
            and not self.coverage_gate_failures
        )

    @property
    def verdict(self) -> str:
        return "PASSED" if self.passed else "FAILED"

    def summary_dict(self) -> dict:
        counts = self.counts
        return {
            "stage_id": self.stage_id,
            "title": self.title,
            "generated_at": self.generated_at,
            "git_revision": self.git_revision,
            "verdict": self.verdict,
            "tests": self.total,
            "test_functions": self.function_count,
            "passed": counts["passed"],
            "failed": counts["failed"],
            "error": counts["error"],
            "skipped": counts["skipped"],
            "statement_coverage": round(self.statement_percent, 2),
            "branch_coverage": round(self.branch_percent, 2),
            "mcdc_coverage": round(self.mcdc_percent, 2),
            "duration_seconds": round(self.duration, 2),
        }


def _percent(part: int, whole: int) -> float:
    return 100.0 if whole == 0 else part * 100.0 / whole


def percent_text(value: float) -> str:
    return f"{value:.1f}%"


def _git_revision(root: Path) -> str:
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=root, capture_output=True, text=True, check=True,
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=no"],
            cwd=root, capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"
    return f"{commit}{' (working tree has uncommitted changes)' if dirty else ''}"


def describe_overall(data: ReportData) -> str:
    """Plain-language summary of the whole run."""
    counts = data.counts
    total = data.total
    if total == 0:
        return "No tests were executed."
    text = (
        f"{counts['passed']} of {total} test executions passed "
        f"({counts['passed'] * 100.0 / total:.1f}%). "
    )
    bad = counts["failed"] + counts["error"]
    if bad:
        text += f"{counts['failed']} failed and {counts['error']} ended with an error. "
    else:
        text += "No test failed and no test raised an error. "
    if counts["skipped"]:
        text += f"{counts['skipped']} skipped. "
    return text.strip()


def describe_group(group: TestGroup) -> str:
    counts = group.counts
    total = group.instance_count
    bad = [t.name for t in group.tests if t.status in ("failed", "error")]
    text = (
        f"{counts['passed']} of {total} executions passed across "
        f"{len(group.tests)} test cases."
    )
    if bad:
        text += " Not successful: " + ", ".join(bad) + "."
    else:
        text += " All test cases in this group were successful."
    return text


def coverage_description(name: str) -> str:
    return COVERAGE_TYPES.get(name, "")
