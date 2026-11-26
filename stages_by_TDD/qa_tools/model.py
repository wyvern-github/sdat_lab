"""Data model and pytest plugin that records documented test results."""

from __future__ import annotations

import inspect
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

import pytest

from .docstrings import DocInfo, parse_docstring
from .mcdc import Recorder

OUTCOMES = ("passed", "failed", "error", "skipped")


@dataclass
class Instance:
    """One executed pytest item (a parameter set of a test function)."""

    nodeid: str
    param_id: str
    outcome: str = "error"
    duration: float = 0.0
    message: str = ""


@dataclass
class TestCase:
    """A test function and all its parametrized instances."""

    __test__ = False

    name: str
    group: str
    lineno: int
    doc: DocInfo
    instances: List[Instance] = field(default_factory=list)

    @property
    def counts(self) -> Counter:
        return Counter(instance.outcome for instance in self.instances)

    @property
    def status(self) -> str:
        counts = self.counts
        for outcome in ("failed", "error", "skipped"):
            if counts[outcome]:
                return outcome
        return "passed"


@dataclass
class TestGroup:
    """All tests of one test module."""

    __test__ = False

    name: str
    path: str
    description: List[str]
    tests: List[TestCase] = field(default_factory=list)

    @property
    def counts(self) -> Counter:
        total: Counter = Counter()
        for test in self.tests:
            total.update(test.counts)
        return total

    @property
    def instance_count(self) -> int:
        return sum(self.counts.values())

    @property
    def status(self) -> str:
        counts = self.counts
        for outcome in ("failed", "error", "skipped"):
            if counts[outcome]:
                return outcome
        return "passed"


def total_counts(groups: List[TestGroup]) -> Counter:
    total: Counter = Counter()
    for group in groups:
        total.update(group.counts)
    return total


def coverage_type_counts(groups: List[TestGroup]) -> Dict[str, Dict[str, int]]:
    """Return, per coverage type, how many test functions and instances use it."""
    result: Dict[str, Dict[str, int]] = {}
    for group in groups:
        for test in group.tests:
            for coverage in set(test.doc.coverage):
                entry = result.setdefault(coverage, {"functions": 0, "instances": 0})
                entry["functions"] += 1
                entry["instances"] += len(test.instances)
    return result


class ResultsPlugin:
    """Collects results and enforces the test-docstring policy."""

    def __init__(self, root: Path, recorder: Optional[Recorder] = None) -> None:
        self.root = root
        self.recorder = recorder
        self.groups: List[TestGroup] = []
        self._instances: Dict[str, Instance] = {}
        self.policy_violations: List[str] = []

    @pytest.hookimpl(trylast=True)
    def pytest_collection_modifyitems(self, items) -> None:
        groups: Dict[str, TestGroup] = {}
        cases: Dict[str, TestCase] = {}
        for item in items:
            function = getattr(item, "function", None)
            if function is None:
                continue
            module_path = Path(str(item.path))
            try:
                relative = str(module_path.resolve().relative_to(self.root.resolve()))
            except ValueError:
                relative = str(module_path)
            group = groups.get(relative)
            if group is None:
                module_doc = inspect.getdoc(item.module) or ""
                description = [
                    part.strip().replace("\n", " ")
                    for part in module_doc.split("\n\n")
                    if part.strip()
                ]
                group = TestGroup(module_path.stem, relative, description)
                groups[relative] = group
                self.groups.append(group)

            case_key = f"{relative}::{getattr(item, 'originalname', item.name)}"
            case = cases.get(case_key)
            if case is None:
                doc = parse_docstring(inspect.getdoc(function))
                for problem in doc.problems:
                    self.policy_violations.append(f"{case_key}: {problem}")
                try:
                    lineno = inspect.getsourcelines(function)[1]
                except (OSError, TypeError):
                    lineno = 0
                case = TestCase(item.originalname, group.name, lineno, doc)
                cases[case_key] = case
                group.tests.append(case)
            param_id = item.callspec.id if hasattr(item, "callspec") else ""
            instance = Instance(item.nodeid, param_id)
            case.instances.append(instance)
            self._instances[item.nodeid] = instance

        if self.policy_violations:
            lines = "\n  ".join(self.policy_violations)
            raise pytest.UsageError(f"Test docstring policy violated:\n  {lines}")

    def pytest_runtest_setup(self, item) -> None:
        if self.recorder is not None:
            self.recorder.current_test = item.nodeid

    def pytest_runtest_teardown(self, item) -> None:
        if self.recorder is not None:
            self.recorder.current_test = ""

    def pytest_runtest_logreport(self, report) -> None:
        instance = self._instances.get(report.nodeid)
        if instance is None:
            return
        instance.duration += report.duration
        if report.when == "setup":
            if report.failed:
                instance.outcome = "error"
                instance.message = _message(report)
            elif report.skipped:
                instance.outcome = "skipped"
                instance.message = _message(report)
        elif report.when == "call":
            if instance.outcome == "error":  # not yet decided by setup
                instance.outcome = report.outcome
                if not report.passed:
                    instance.message = _message(report)
        elif report.when == "teardown" and report.failed:
            instance.outcome = "error"
            instance.message = _message(report)


def _message(report) -> str:
    text = getattr(report, "longreprtext", "") or ""
    lines = [line for line in text.strip().splitlines() if line.strip()]
    return "\n".join(lines[-12:])[:1800]
