"""Markdown report writer."""

from __future__ import annotations

import json
from pathlib import Path
from typing import List

from .docstrings import COVERAGE_TYPES
from .mcdc import DecisionResult, relative_file
from .model import TestCase, TestGroup
from .report import (
    ReportData,
    coverage_description,
    describe_group,
    describe_overall,
    percent_text,
)

STATUS_LABEL = {"passed": "PASS", "failed": "FAIL", "error": "ERROR", "skipped": "SKIP"}


def text_bar(percent: float, width: int = 20) -> str:
    filled = int(round(width * percent / 100.0))
    return "`" + "#" * filled + "." * (width - filled) + "`"


def _cell(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def _items(lines: List[str]) -> str:
    out: List[str] = []
    for index, line in enumerate(lines):
        if index and not (line.startswith("- ") and lines[index - 1].startswith("- ")):
            out.append("")
        out.append(line)
    return "\n".join(out)


def vector_text(vector) -> str:
    return "".join("-" if v is None else ("T" if v else "F") for v in vector)


def short_test_name(nodeid: str) -> str:
    return nodeid.split("::", 1)[-1]


def pair_tests(condition) -> List[str]:
    """One representative test per vector of an independence pair."""
    names = []
    for tests in condition.tests:
        if tests:
            names.append(short_test_name(sorted(tests)[0]))
    return names


def write_markdown(data: ReportData, out_dir: Path) -> List[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    groups_dir = out_dir / "groups"
    groups_dir.mkdir(exist_ok=True)
    written = [
        _write(out_dir / "README.md", _summary(data)),
        _write(out_dir / "mcdc_analysis.md", _mcdc(data)),
        _write(out_dir / "results.json", json.dumps(data.summary_dict(), indent=2) + "\n"),
    ]
    for group in data.groups:
        written.append(_write(groups_dir / f"{group.name}.md", _group(data, group)))
    return written


def _write(path: Path, text: str) -> Path:
    path.write_text(text, encoding="utf-8")
    return path


def _summary(data: ReportData) -> str:
    counts = data.counts
    lines = [
        f"# {data.title} - test report",
        "",
        f"**Result: {data.verdict}**  ",
        describe_overall(data),
        "",
        "| Item | Value |",
        "| --- | --- |",
        f"| Generated | {data.generated_at} |",
        f"| Git revision | {_cell(data.git_revision)} |",
        f"| Python | {data.python_version} |",
        f"| Platform | {_cell(data.platform_name)} |",
        f"| Duration | {data.duration:.2f} s |",
        f"| Test cases (functions) | {data.function_count} |",
        f"| Test executions (incl. parameter sets) | {data.total} |",
        "",
        "Full reports of this run: "
        f"[HTML]({data.stage_id}_test_report.html), "
        f"[PDF]({data.stage_id}_test_report.pdf), "
        "[MC/DC analysis](mcdc_analysis.md).",
        "",
        "## Overall metrics",
        "",
        "| Outcome | Executions | Share |",
        "| --- | ---: | --- |",
    ]
    for outcome in ("passed", "failed", "error", "skipped"):
        share = counts[outcome] * 100.0 / data.total if data.total else 0.0
        lines.append(
            f"| {STATUS_LABEL[outcome]} | {counts[outcome]} | "
            f"{text_bar(share)} {percent_text(share)} |"
        )

    lines += [
        "",
        "## Coverage metrics",
        "",
        "| Metric | Result | Required | Meaning |",
        "| --- | --- | ---: | --- |",
        f"| Statement | {text_bar(data.statement_percent)} {percent_text(data.statement_percent)} "
        f"| {data.thresholds.get('statement', 0):.0f}% | Share of executable statements run by the tests. |",
        f"| Branch | {text_bar(data.branch_percent)} {percent_text(data.branch_percent)} "
        f"| {data.thresholds.get('branch', 0):.0f}% | Share of decision outcomes (true/false jumps) taken. |",
        f"| MC/DC | {text_bar(data.mcdc_percent)} {percent_text(data.mcdc_percent)} "
        f"({data.mcdc_covered}/{data.mcdc_conditions} conditions) "
        f"| {data.thresholds.get('MC/DC', 0):.0f}% | Conditions of multi-condition decisions with a measured independence pair. |",
    ]
    if data.coverage_gate_failures:
        lines += ["", "**Coverage gate failures:**", ""]
        lines += [f"- {failure}" for failure in data.coverage_gate_failures]

    lines += [
        "",
        "### Coverage per source file",
        "",
        "| File | Statements | Branches | MC/DC conditions |",
        "| --- | --- | --- | --- |",
    ]
    for file in data.files:
        mcdc = [r for r in data.decisions if relative_file(r, data.root) == file.path]
        total = sum(len(r.conditions) for r in mcdc)
        covered = sum(r.covered_count for r in mcdc)
        lines.append(
            f"| {file.path} | {file.covered_statements}/{file.statements} "
            f"| {file.covered_branches}/{file.branches} "
            f"| {covered}/{total} |"
        )
    for file in data.files:
        if file.missing_lines or file.missing_branches:
            lines += [
                "",
                f"Missed in {file.path}: lines {file.missing_lines or '-'}, "
                f"branches {file.missing_branches or '-'}.",
            ]

    lines += [
        "",
        "## Test groups",
        "",
        "| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
    ]
    for group in data.groups:
        c = group.counts
        lines.append(
            f"| [{group.name}](groups/{group.name}.md) | {len(group.tests)} | "
            f"{group.instance_count} | {c['passed']} | {c['failed']} | {c['error']} | "
            f"{c['skipped']} | {STATUS_LABEL[group.status]} |"
        )
    lines += ["", "Group descriptions:", ""]
    for group in data.groups:
        lines.append(f"- **{group.name}**: {describe_group(group)}")

    lines += [
        "",
        "## Test cases by coverage technique",
        "",
        "| Technique | Test cases | Executions | Description |",
        "| --- | ---: | ---: | --- |",
    ]
    for name in COVERAGE_TYPES:
        entry = data.coverage_types.get(name, {"functions": 0, "instances": 0})
        lines.append(
            f"| {name} | {entry['functions']} | {entry['instances']} | "
            f"{_cell(coverage_description(name))} |"
        )

    failing = [
        (group, test)
        for group in data.groups
        for test in group.tests
        if test.status in ("failed", "error")
    ]
    lines += ["", "## Unsuccessful tests", ""]
    if not failing:
        lines.append("None. Every executed test passed.")
    for group, test in failing:
        lines.append(f"- `{group.name}::{test.name}`")
        for instance in test.instances:
            if instance.outcome in ("failed", "error"):
                lines.append(
                    f"  - `{instance.param_id or 'no parameters'}`: {instance.outcome}"
                )
    lines.append("")
    return "\n".join(lines)


def _group(data: ReportData, group: TestGroup) -> str:
    c = group.counts
    share = c["passed"] * 100.0 / group.instance_count if group.instance_count else 0.0
    lines = [
        f"# Test group: {group.name}",
        "",
        f"Source: `{group.path}`  ",
        f"Run: {data.generated_at} (revision {_cell(data.git_revision)})",
        "",
    ]
    for paragraph in group.description:
        lines += [paragraph, ""]
    lines += [
        f"**Status: {STATUS_LABEL[group.status]}** - {describe_group(group)}",
        "",
        "| Passed | Failed | Errors | Skipped | Executions |",
        "| ---: | ---: | ---: | ---: | ---: |",
        f"| {c['passed']} | {c['failed']} | {c['error']} | {c['skipped']} | {group.instance_count} |",
        "",
        f"{text_bar(share)} {c['passed']}/{group.instance_count} passed",
        "",
        "| Test case | Coverage | Executions | Status |",
        "| --- | --- | ---: | --- |",
    ]
    for test in group.tests:
        lines.append(
            f"| [{test.name}](#{test.name}) | "
            f"{', '.join(test.doc.coverage)} | {len(test.instances)} | "
            f"{STATUS_LABEL[test.status]} |"
        )
    for test in group.tests:
        lines += _test_section(test)
    lines.append("")
    return "\n".join(lines)


def _test_section(test: TestCase) -> List[str]:
    c = test.counts
    lines = [
        "",
        f"## {test.name}",
        "",
        f"**{test.doc.title}**",
        "",
        f"- Result: **{STATUS_LABEL[test.status]}** "
        f"({c['passed']} passed, {c['failed']} failed, {c['error']} errors, "
        f"{c['skipped']} skipped of {len(test.instances)})",
        f"- Coverage type: {', '.join(test.doc.coverage)}",
        "",
        "Test situation:",
        "",
        _items(test.doc.situation),
        "",
        "Why this test exists and what it covers:",
        "",
        _items(test.doc.detail),
        "",
        "Expected result:",
        "",
        _items(test.doc.expected),
    ]
    if any(instance.param_id for instance in test.instances):
        lines += [
            "",
            "<details><summary>Executions</summary>",
            "",
            "| Parameters | Result | Time |",
            "| --- | --- | ---: |",
        ]
        for instance in test.instances:
            lines.append(
                f"| {_cell(instance.param_id)} | {STATUS_LABEL[instance.outcome]} "
                f"| {instance.duration * 1000:.1f} ms |"
            )
        lines += ["", "</details>"]
    for instance in test.instances:
        if instance.outcome in ("failed", "error") and instance.message:
            lines += [
                "",
                f"Failure `{instance.param_id}`:",
                "",
                "```text",
                instance.message,
                "```",
            ]
    return lines


def _mcdc(data: ReportData) -> str:
    lines = [
        f"# {data.title} - MC/DC analysis",
        "",
        f"Run: {data.generated_at} (revision {_cell(data.git_revision)})",
        "",
        "Every `and` / `or` expression of the stage source files is instrumented "
        "while the tests run. For each condition the report lists an "
        "independence pair: two evaluations in which only that condition "
        "(among the evaluated ones) differs and the decision outcome flips "
        "(masking MC/DC; short-circuited conditions are marked `-`).",
        "",
        f"**MC/DC coverage: {percent_text(data.mcdc_percent)} "
        f"({data.mcdc_covered}/{data.mcdc_conditions} conditions)**",
    ]
    if not data.decisions:
        lines += ["", "The source files contain no multi-condition decisions."]
    for result in data.decisions:
        lines += _decision_block(data, result)
    lines.append("")
    return "\n".join(lines)


def _decision_block(data: ReportData, result: DecisionResult) -> List[str]:
    decision = result.decision
    lines = [
        "",
        f"## {relative_file(result, data.root)}:{decision.line}",
        "",
        f"`{_cell(decision.text)}`",
        "",
        "Outcomes observed: "
        + ", ".join(str(o) for o in sorted(result.outcomes_seen, reverse=True)),
        "",
        "| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |",
        "| ---: | --- | --- | --- | --- |",
    ]
    for index, condition in enumerate(result.conditions, start=1):
        if condition.pair:
            va, vb, oa, ob = condition.pair
            pair = f"{vector_text(va)} -> {oa}; {vector_text(vb)} -> {ob}"
            tests = "; ".join(pair_tests(condition))
        else:
            pair, tests = "none found", ""
        lines.append(
            f"| C{index} | `{_cell(condition.text)}` | {pair} | {_cell(tests)} | "
            f"{'yes' if condition.covered else 'NO'} |"
        )
    return lines
