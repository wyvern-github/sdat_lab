"""Single-file HTML report writer (inline CSS and SVG, no external assets)."""

from __future__ import annotations

from html import escape
from pathlib import Path
from typing import Dict, List

from .docstrings import COVERAGE_TYPES
from .mcdc import relative_file
from .model import TestCase, TestGroup
from .render_md import pair_tests, vector_text
from .report import (
    ReportData,
    coverage_description,
    describe_group,
    describe_overall,
    percent_text,
)

COLORS = {
    "passed": "#1a7f4b",
    "failed": "#c62828",
    "error": "#e07b00",
    "skipped": "#7a8794",
}
LABELS = {"passed": "Passed", "failed": "Failed", "error": "Error", "skipped": "Skipped"}

CSS = """
:root{--ink:#1f2933;--muted:#5f6c7b;--line:#d9e0e7;--bg:#f4f6f9;--card:#fff;--accent:#2457c5}
*{box-sizing:border-box}
body{margin:0;font:15px/1.5 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
header{background:linear-gradient(120deg,#16294f,#2457c5);color:#fff;padding:28px 40px}
header h1{margin:0 0 4px;font-size:28px}
header p{margin:0;opacity:.85}
nav{background:#fff;border-bottom:1px solid var(--line);padding:10px 40px;position:sticky;top:0;z-index:5}
nav a{margin-right:18px;color:var(--accent);text-decoration:none;font-weight:600;font-size:14px}
main{max-width:1180px;margin:0 auto;padding:24px 28px 60px}
section{margin-bottom:34px;scroll-margin-top:60px}
h3{scroll-margin-top:60px}
h2{border-bottom:2px solid var(--line);padding-bottom:6px;margin-top:0}
h3{margin:18px 0 6px}
.banner{padding:16px 22px;border-radius:10px;color:#fff;font-size:20px;font-weight:700;margin-bottom:14px}
.banner small{display:block;font-size:14px;font-weight:400;opacity:.92;margin-top:4px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:14px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.card .v{font-size:28px;font-weight:700}
.card .l{color:var(--muted);font-size:13px}
.panel{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:12px 0}
.flex{display:flex;gap:28px;align-items:center;flex-wrap:wrap}
table{border-collapse:collapse;width:100%;background:#fff;font-size:14px}
th,td{border:1px solid var(--line);padding:6px 9px;text-align:left;vertical-align:top}
th{background:#eef2f7}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
code{background:#eef2f7;padding:1px 5px;border-radius:4px;font-size:13px}
.bar{display:flex;height:16px;border-radius:8px;overflow:hidden;background:#e5e9ef;min-width:160px}
.bar span{display:block;height:100%}
.pill{display:inline-block;border-radius:10px;padding:1px 9px;color:#fff;font-size:12px;font-weight:700}
.chip{display:inline-block;border-radius:6px;padding:1px 7px;margin-right:4px;background:#e3ebfb;color:#17408f;font-size:12px;font-weight:700}
.muted{color:var(--muted)}
.test{background:var(--card);border:1px solid var(--line);border-left:6px solid var(--line);border-radius:8px;padding:12px 16px;margin:12px 0}
.test.passed{border-left-color:var(--p)}
.test h4{margin:0 0 4px;font-size:16px}
.test .name{font-family:Menlo,Consolas,monospace;font-size:12.5px;color:var(--muted)}
.test h5{margin:10px 0 2px;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
.test p,.test ul{margin:2px 0}
details{margin-top:8px}
summary{cursor:pointer;color:var(--accent);font-weight:600}
pre{background:#271c1c;color:#ffd7d7;padding:10px;border-radius:6px;overflow:auto;font-size:12px}
.legend span{margin-right:14px;font-size:13px}
.dot{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:4px;vertical-align:-1px}
footer{color:var(--muted);font-size:12px;padding:20px 40px}
@media print{nav{display:none}header{padding:14px}.test{break-inside:avoid}}
"""


def _e(text) -> str:
    return escape(str(text))


def donut_svg(counts, size: int = 190) -> str:
    total = sum(counts.values())
    radius, stroke = size / 2 - 16, 26
    circumference = 2 * 3.141592653589793 * radius
    cx = cy = size / 2
    parts = [
        f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" role="img" '
        f'aria-label="Test result distribution">'
    ]
    parts.append(
        f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="#e5e9ef" '
        f'stroke-width="{stroke}"/>'
    )
    offset = 0.0
    for outcome in ("passed", "failed", "error", "skipped"):
        if not counts[outcome] or not total:
            continue
        length = circumference * counts[outcome] / total
        parts.append(
            f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" '
            f'stroke="{COLORS[outcome]}" stroke-width="{stroke}" '
            f'stroke-dasharray="{length:.2f} {circumference - length:.2f}" '
            f'stroke-dashoffset="{-offset:.2f}" transform="rotate(-90 {cx} {cy})"/>'
        )
        offset += length
    share = counts["passed"] * 100.0 / total if total else 0.0
    parts.append(
        f'<text x="{cx}" y="{cy - 2}" text-anchor="middle" font-size="30" '
        f'font-weight="700" fill="#1f2933">{share:.0f}%</text>'
        f'<text x="{cx}" y="{cy + 20}" text-anchor="middle" font-size="12" '
        f'fill="#5f6c7b">passed</text></svg>'
    )
    return "".join(parts)


def stacked_bar(counts) -> str:
    total = sum(counts.values())
    if not total:
        return '<div class="bar"></div>'
    segments = "".join(
        f'<span style="width:{counts[o] * 100.0 / total:.2f}%;background:{COLORS[o]}" '
        f'title="{LABELS[o]}: {counts[o]}"></span>'
        for o in ("passed", "failed", "error", "skipped")
        if counts[o]
    )
    return f'<div class="bar">{segments}</div>'


def percent_bar(value: float, color: str = "#2457c5") -> str:
    return (
        f'<div class="bar"><span style="width:{max(0.0, min(100.0, value)):.2f}%;'
        f'background:{color}"></span></div>'
    )


def _pill(status: str) -> str:
    return f'<span class="pill" style="background:{COLORS[status]}">{LABELS[status]}</span>'


def _legend() -> str:
    return '<p class="legend">' + "".join(
        f'<span><i class="dot" style="background:{COLORS[o]}"></i>{LABELS[o]}</span>'
        for o in COLORS
    ) + "</p>"


def _blocks(lines: List[str]) -> str:
    out, bullets = [], []

    def flush() -> None:
        if bullets:
            out.append("<ul>" + "".join(f"<li>{_e(b)}</li>" for b in bullets) + "</ul>")
            bullets.clear()

    for line in lines:
        if line.startswith("- "):
            bullets.append(line[2:])
        else:
            flush()
            out.append(f"<p>{_e(line)}</p>")
    flush()
    return "".join(out)


def _test_card(test: TestCase) -> str:
    c = test.counts
    chips = "".join(f'<span class="chip" title="{_e(coverage_description(t))}">{_e(t)}</span>' for t in test.doc.coverage)
    parts = [
        f'<div class="test {test.status}" id="t-{_e(test.group)}-{_e(test.name)}" '
        f'style="--p:{COLORS[test.status]};border-left-color:{COLORS[test.status]}">',
        f"<h4>{_pill(test.status)} {_e(test.doc.title)}</h4>",
        f'<div class="name">{_e(test.name)} - {c["passed"]}/{len(test.instances)} executions passed</div>',
        f"<div style='margin-top:6px'>{chips}</div>",
        "<h5>Test situation</h5>" + _blocks(test.doc.situation),
        "<h5>Why it exists / what it covers</h5>" + _blocks(test.doc.detail),
        "<h5>Expected result</h5>" + _blocks(test.doc.expected),
    ]
    if any(i.param_id for i in test.instances):
        rows = "".join(
            f"<tr><td>{_e(i.param_id)}</td><td>{_pill(i.outcome)}</td>"
            f"<td class='n'>{i.duration * 1000:.1f} ms</td></tr>"
            for i in test.instances
        )
        parts.append(
            f"<details><summary>{len(test.instances)} executions</summary>"
            f"<table><tr><th>Parameters</th><th>Result</th><th class='n'>Time</th></tr>{rows}</table></details>"
        )
    for instance in test.instances:
        if instance.outcome in ("failed", "error") and instance.message:
            parts.append(f"<pre>{_e(instance.param_id)}\n{_e(instance.message)}</pre>")
    parts.append("</div>")
    return "".join(parts)


def render_html(data: ReportData) -> str:
    counts = data.counts
    color = COLORS["passed"] if data.passed else COLORS["failed"]
    body: List[str] = []

    body.append(
        f'<div class="banner" style="background:{color}">Result: {data.verdict}'
        f"<small>{_e(describe_overall(data))}</small></div>"
    )
    for failure in data.coverage_gate_failures:
        body.append(f'<div class="panel" style="border-color:{COLORS["failed"]}">{_e(failure)}</div>')
    cards = [
        (data.function_count, "test cases"),
        (data.total, "test executions"),
        (counts["passed"], "passed"),
        (counts["failed"] + counts["error"], "failed / errors"),
        (percent_text(data.statement_percent), "statement coverage"),
        (percent_text(data.branch_percent), "branch coverage"),
        (percent_text(data.mcdc_percent), "MC/DC coverage"),
        (f"{data.duration:.1f} s", "run time"),
    ]
    body.append(
        '<div class="cards">'
        + "".join(f'<div class="card"><div class="v">{_e(v)}</div><div class="l">{_e(l)}</div></div>' for v, l in cards)
        + "</div>"
    )

    # Overview
    body.append('<section id="overview"><h2>Overall result overview</h2><div class="panel flex">')
    body.append(donut_svg(counts))
    body.append(
        "<div><p>" + _e(describe_overall(data)) + "</p>"
        "<p class='muted'>A <b>test case</b> is one test function; parametrized "
        "functions run once per parameter set, each counted as an execution.</p>"
        + _legend()
        + "<table style='max-width:420px'><tr><th>Outcome</th><th class='n'>Executions</th><th class='n'>Share</th></tr>"
        + "".join(
            f"<tr><td>{_pill(o)}</td><td class='n'>{counts[o]}</td>"
            f"<td class='n'>{(counts[o] * 100.0 / data.total if data.total else 0):.1f}%</td></tr>"
            for o in COLORS
        )
        + "</table></div></div></section>"
    )

    # Groups
    body.append('<section id="groups"><h2>Results per test group</h2>')
    body.append(
        "<p class='muted'>A test group is one test file. Bars show the share of "
        "passed (green), failed (red), error (orange), and skipped (grey) executions.</p>"
        + _legend()
    )
    body.append(
        "<table><tr><th>Group</th><th class='n'>Cases</th><th class='n'>Executions</th>"
        "<th class='n'>Passed</th><th class='n'>Failed</th><th class='n'>Errors</th>"
        "<th>Distribution</th><th>Status</th></tr>"
    )
    for group in data.groups:
        c = group.counts
        body.append(
            f"<tr><td><a href='#g-{_e(group.name)}'>{_e(group.name)}</a></td>"
            f"<td class='n'>{len(group.tests)}</td><td class='n'>{group.instance_count}</td>"
            f"<td class='n'>{c['passed']}</td><td class='n'>{c['failed']}</td><td class='n'>{c['error']}</td>"
            f"<td style='min-width:200px'>{stacked_bar(c)}</td><td>{_pill(group.status)}</td></tr>"
        )
    body.append("</table>")
    for group in data.groups:
        body.append(f"<p><b>{_e(group.name)}</b>: {_e(describe_group(group))}</p>")
    body.append("</section>")

    # Coverage
    body.append('<section id="coverage"><h2>Coverage metrics</h2><div class="panel">')
    for name, value, text in (
        ("Statement coverage", data.statement_percent,
         "Share of executable statements that at least one test executed."),
        ("Branch coverage", data.branch_percent,
         "Share of decision outcomes (every if/loop/boolean jump taken both ways)."),
        ("MC/DC coverage", data.mcdc_percent,
         f"{data.mcdc_covered} of {data.mcdc_conditions} conditions of multi-condition decisions "
         "have a measured independence pair (see below)."),
    ):
        body.append(
            f"<div style='margin:8px 0'><b>{name}: {percent_text(value)}</b> "
            f"<span class='muted'>- {_e(text)}</span>{percent_bar(value, '#1a7f4b' if value >= 100 else '#e07b00')}</div>"
        )
    body.append("</div>")
    body.append(
        "<table><tr><th>Source file</th><th class='n'>Statements</th><th class='n'>Branches</th>"
        "<th class='n'>MC/DC conditions</th><th>Missed</th></tr>"
    )
    for file in data.files:
        mcdc = [r for r in data.decisions if relative_file(r, data.root) == file.path]
        missed = ""
        if file.missing_lines or file.missing_branches:
            missed = f"lines {file.missing_lines}; branches {file.missing_branches}"
        body.append(
            f"<tr><td><code>{_e(file.path)}</code></td>"
            f"<td class='n'>{file.covered_statements}/{file.statements}</td>"
            f"<td class='n'>{file.covered_branches}/{file.branches}</td>"
            f"<td class='n'>{sum(r.covered_count for r in mcdc)}/{sum(len(r.conditions) for r in mcdc)}</td>"
            f"<td>{_e(missed) or '-'}</td></tr>"
        )
    body.append("</table></section>")

    # Techniques
    body.append('<section id="techniques"><h2>Test cases by coverage technique</h2>')
    body.append("<table><tr><th>Technique</th><th class='n'>Test cases</th><th class='n'>Executions</th><th>Share of cases</th><th>Meaning</th></tr>")
    for name in COVERAGE_TYPES:
        entry = data.coverage_types.get(name, {"functions": 0, "instances": 0})
        share = entry["functions"] * 100.0 / data.function_count if data.function_count else 0
        body.append(
            f"<tr><td><span class='chip'>{name}</span></td><td class='n'>{entry['functions']}</td>"
            f"<td class='n'>{entry['instances']}</td><td style='min-width:140px'>{percent_bar(share)}</td>"
            f"<td>{_e(COVERAGE_TYPES[name])}</td></tr>"
        )
    body.append("</table><p class='muted'>A test case may use several techniques.</p></section>")

    # MC/DC
    body.append('<section id="mcdc"><h2>MC/DC analysis</h2>')
    body.append(
        "<p>Every <code>and</code>/<code>or</code> expression is instrumented while the tests run. "
        "A condition is covered when two executions exist in which it takes both values, the "
        "decision outcome flips, and every other <i>evaluated</i> condition is unchanged "
        "(masking MC/DC). Vectors list the conditions in order: T = true, F = false, "
        "- = not evaluated (short-circuit).</p>"
    )
    if not data.decisions:
        body.append("<p>The source files contain no multi-condition decisions.</p>")
    else:
        body.append(
            "<table><tr><th>Location</th><th>Decision / condition</th><th>Independence pair</th>"
            "<th>Tests</th><th>Covered</th></tr>"
        )
        for result in data.decisions:
            location = f"{relative_file(result, data.root)}:{result.decision.line}"
            body.append(
                f"<tr style='background:#eef2f7'><td><code>{_e(location)}</code></td>"
                f"<td colspan='4'><code>{_e(result.decision.text)}</code> - "
                f"{result.covered_count}/{len(result.conditions)} conditions covered</td></tr>"
            )
            for index, condition in enumerate(result.conditions, start=1):
                if condition.pair:
                    va, vb, oa, ob = condition.pair
                    pair = f"{vector_text(va)} -> {oa}<br>{vector_text(vb)} -> {ob}"
                    tests = "<br>".join(_e(t) for t in pair_tests(condition))
                else:
                    pair, tests = "none found", ""
                body.append(
                    f"<tr><td>C{index}</td><td><code>{_e(condition.text)}</code></td>"
                    f"<td>{pair}</td><td style='font-size:12px'>{tests}</td>"
                    f"<td>{'yes' if condition.covered else '<b style=color:#c62828>NO</b>'}</td></tr>"
                )
        body.append("</table>")
    body.append("</section>")

    # Failures
    failing = [(g, t) for g in data.groups for t in g.tests if t.status in ("failed", "error")]
    body.append('<section id="failures"><h2>Unsuccessful tests</h2>')
    if not failing:
        body.append("<p>None. Every executed test passed.</p>")
    for _group, test in failing:
        body.append(_test_card(test))
    body.append("</section>")

    # Details
    body.append('<section id="details"><h2>Test case descriptions and results</h2>')
    body.append("<p class='muted'>Every test case documents its situation, the reason it exists, the coverage technique it applies, and the expected result.</p>")
    for group in data.groups:
        c = group.counts
        body.append(f"<h3 id='g-{_e(group.name)}'>{_e(group.name)} {_pill(group.status)}</h3>")
        body.append(f"<div class='panel'><div class='flex'><div style='min-width:260px;flex:1'>{stacked_bar(c)}"
                    f"<div class='muted'>{c['passed']} passed, {c['failed']} failed, {c['error']} errors, "
                    f"{c['skipped']} skipped</div></div></div>"
                    + "".join(f"<p>{_e(p)}</p>" for p in group.description)
                    + f"<p><b>{_e(describe_group(group))}</b></p><p class='muted'>Source: <code>{_e(group.path)}</code></p></div>")
        for test in group.tests:
            body.append(_test_card(test))
    body.append("</section>")

    nav = "".join(
        f'<a href="#{i}">{t}</a>'
        for i, t in (("overview", "Overview"), ("groups", "Groups"), ("coverage", "Coverage"),
                     ("techniques", "Techniques"), ("mcdc", "MC/DC"), ("failures", "Failures"),
                     ("details", "Test cases"))
    )
    return (
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
        f"<title>{_e(data.title)} - test report</title>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<style>{CSS}</style></head><body>"
        f"<header><h1>{_e(data.title)} - test report</h1>"
        f"<p>Generated {_e(data.generated_at)} | revision {_e(data.git_revision)} | "
        f"Python {_e(data.python_version)} | {_e(data.platform_name)}</p></header>"
        f"<nav>{nav}</nav><main>{''.join(body)}</main>"
        "<footer>Generated automatically by qa_tools from the pytest run.</footer>"
        "</body></html>"
    )


def write_html(data: ReportData, path: Path) -> Path:
    path.write_text(render_html(data), encoding="utf-8")
    return path
