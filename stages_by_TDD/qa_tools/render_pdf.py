"""PDF report writer (reportlab)."""

from __future__ import annotations

from pathlib import Path
from typing import List
from xml.sax.saxutils import escape

from reportlab.graphics.charts.piecharts import Pie
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from .docstrings import COVERAGE_TYPES
from .mcdc import relative_file
from .model import TestCase
from .render_md import pair_tests, vector_text
from .report import ReportData, describe_group, describe_overall, percent_text

PALETTE = {
    "passed": colors.HexColor("#1a7f4b"),
    "failed": colors.HexColor("#c62828"),
    "error": colors.HexColor("#e07b00"),
    "skipped": colors.HexColor("#7a8794"),
}
LABELS = {"passed": "Passed", "failed": "Failed", "error": "Error", "skipped": "Skipped"}
INK = colors.HexColor("#1f2933")
MUTED = colors.HexColor("#5f6c7b")
LINE = colors.HexColor("#d9e0e7")
HEAD_BG = colors.HexColor("#eef2f7")
ACCENT = colors.HexColor("#2457c5")
_REPLACEMENTS = {
    "\u2192": "->", "\u2190": "<-", "\u2265": ">=", "\u2264": "<=", "\u2713": "ok",
    "\u2717": "x", "\u2260": "!=", "\u2013": "-", "\u2014": "-", "\u2018": "'",
    "\u2019": "'", "\u201c": '"', "\u201d": '"', "\u00a0": " ",
}


def clean(text) -> str:
    text = str(text)
    for old, new in _REPLACEMENTS.items():
        text = text.replace(old, new)
    return text.encode("cp1252", "replace").decode("cp1252")


def status_para(status: str, style) -> Paragraph:
    return Paragraph(
        f'<font color="{PALETTE[status].hexval().replace("0x", "#")}"><b>{LABELS[status].upper()}</b></font>',
        style,
    )


def para(text, style) -> Paragraph:
    return Paragraph(escape(clean(text)), style)


def _styles():
    base = getSampleStyleSheet()
    styles = {
        "title": ParagraphStyle("t", parent=base["Title"], fontSize=24, textColor=INK, alignment=TA_LEFT, spaceAfter=4),
        "h1": ParagraphStyle("h1", parent=base["Heading1"], fontSize=16, textColor=ACCENT, spaceBefore=12, spaceAfter=6),
        "h2": ParagraphStyle("h2", parent=base["Heading2"], fontSize=12.5, textColor=INK, spaceBefore=10, spaceAfter=4),
        "body": ParagraphStyle("b", parent=base["BodyText"], fontSize=9.5, leading=12.5, textColor=INK),
        "small": ParagraphStyle("s", parent=base["BodyText"], fontSize=8, leading=10, textColor=INK),
        "muted": ParagraphStyle("m", parent=base["BodyText"], fontSize=8.5, leading=11, textColor=MUTED),
        "cell": ParagraphStyle("c", parent=base["BodyText"], fontSize=8.5, leading=10.5, textColor=INK),
        "head": ParagraphStyle("hd", parent=base["BodyText"], fontSize=8.5, leading=10.5, textColor=INK, fontName="Helvetica-Bold"),
        "label": ParagraphStyle("l", parent=base["BodyText"], fontSize=7.5, leading=9, textColor=MUTED, fontName="Helvetica-Bold", spaceBefore=4),
        "mono": ParagraphStyle("mo", parent=base["Code"], fontSize=7, leading=8.5, textColor=colors.HexColor("#7a1f1f")),
    }
    return styles


def _bar(percent: float, width: float = 120, height: float = 9, color=ACCENT) -> Drawing:
    drawing = Drawing(width, height)
    drawing.add(Rect(0, 0, width, height, fillColor=colors.HexColor("#e5e9ef"), strokeColor=None))
    drawing.add(Rect(0, 0, width * max(0.0, min(100.0, percent)) / 100.0, height, fillColor=color, strokeColor=None))
    return drawing


def _stacked(counts, width: float = 120, height: float = 9) -> Drawing:
    drawing = Drawing(width, height)
    drawing.add(Rect(0, 0, width, height, fillColor=colors.HexColor("#e5e9ef"), strokeColor=None))
    total = sum(counts.values())
    x = 0.0
    for outcome in ("passed", "failed", "error", "skipped"):
        if counts[outcome] and total:
            w = width * counts[outcome] / total
            drawing.add(Rect(x, 0, w, height, fillColor=PALETTE[outcome], strokeColor=None))
            x += w
    return drawing


def _pie(counts, styles) -> Drawing:
    drawing = Drawing(150, 130)
    total = sum(counts.values())
    pie = Pie()
    pie.x, pie.y, pie.width, pie.height = 15, 10, 110, 110
    if total:
        outcomes = [o for o in PALETTE if counts[o]]
        pie.data = [counts[o] for o in outcomes]
        for index, outcome in enumerate(outcomes):
            pie.slices[index].fillColor = PALETTE[outcome]
            pie.slices[index].strokeColor = colors.white
    else:
        pie.data = [1]
        pie.slices[0].fillColor = colors.HexColor("#e5e9ef")
    drawing.add(pie)
    share = counts["passed"] * 100.0 / total if total else 0.0
    drawing.add(String(70, 0, f"{share:.0f}% passed", fontSize=9, fontName="Helvetica", textAnchor="middle", fillColor=INK))
    return drawing


def _table(rows, widths, header=True, extra=None):
    table = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    style = [
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if header:
        style.append(("BACKGROUND", (0, 0), (-1, 0), HEAD_BG))
    table.setStyle(TableStyle(style + (extra or [])))
    return table


def _blocks(lines: List[str], style) -> list:
    flow = []
    for line in lines:
        text = ("\u2022 " + line[2:]) if line.startswith("- ") else line
        flow.append(
            Paragraph(
                escape(clean(text.replace("\u2022", "*"))),
                ParagraphStyle("x", parent=style, leftIndent=8 if line.startswith("- ") else 0),
            )
        )
    return flow


def _test_flow(test: TestCase, styles) -> list:
    c = test.counts
    flow = [
        Table(
            [[para(LABELS[test.status].upper(), ParagraphStyle("pill", parent=styles["head"], textColor=colors.white)),
              para(test.doc.title, styles["head"])]],
            colWidths=[17 * mm, 153 * mm],
            style=TableStyle([
                ("BACKGROUND", (0, 0), (0, 0), PALETTE[test.status]),
                ("BOX", (0, 0), (-1, -1), 0.4, LINE),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]),
        ),
        para(
            f"{test.name} | coverage: {', '.join(test.doc.coverage)} | "
            f"{c['passed']}/{len(test.instances)} executions passed",
            styles["muted"],
        ),
        para("TEST SITUATION", styles["label"]),
        *_blocks(test.doc.situation, styles["small"]),
        para("WHY IT EXISTS / WHAT IT COVERS", styles["label"]),
        *_blocks(test.doc.detail, styles["small"]),
        para("EXPECTED RESULT", styles["label"]),
        *_blocks(test.doc.expected, styles["small"]),
    ]
    parametrized = [i for i in test.instances if i.param_id]
    if parametrized:
        shown = parametrized[:40]
        text = "; ".join(f"{i.param_id}={LABELS[i.outcome]}" for i in shown)
        if len(parametrized) > len(shown):
            text += f"; ... (+{len(parametrized) - len(shown)} more, see HTML/Markdown report)"
        flow.append(para("EXECUTIONS", styles["label"]))
        flow.append(para(text, styles["small"]))
    for instance in test.instances:
        if instance.outcome in ("failed", "error") and instance.message:
            flow.append(para(f"{instance.param_id}: {instance.message}"[:900], styles["mono"]))
    flow.append(Spacer(1, 7))
    return flow


def write_pdf(data: ReportData, path: Path) -> Path:
    styles = _styles()
    counts = data.counts
    story: list = []

    story.append(para(f"{data.title} - test report", styles["title"]))
    story.append(para(
        f"Generated {data.generated_at} | revision {data.git_revision} | "
        f"Python {data.python_version} | {data.platform_name}",
        styles["muted"],
    ))
    story.append(Spacer(1, 8))
    verdict_color = PALETTE["passed"] if data.passed else PALETTE["failed"]
    story.append(Table(
        [[para(f"Result: {data.verdict}", ParagraphStyle("v", parent=styles["h1"], textColor=colors.white, spaceBefore=0, spaceAfter=2)),
          ],
         [para(describe_overall(data), ParagraphStyle("vb", parent=styles["body"], textColor=colors.white))]],
        colWidths=[170 * mm],
        style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), verdict_color), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 4)]),
    ))
    for failure in data.coverage_gate_failures:
        story.append(para("Coverage gate: " + failure, styles["body"]))

    story.append(para("Overall result overview", styles["h1"]))
    summary_rows = [[para("Outcome", styles["head"]), para("Executions", styles["head"]), para("Share", styles["head"])]]
    for outcome in PALETTE:
        share = counts[outcome] * 100.0 / data.total if data.total else 0.0
        summary_rows.append([status_para(outcome, styles["cell"]), para(str(counts[outcome]), styles["cell"]), para(f"{share:.1f}%", styles["cell"])])
    summary_rows.append([para("Test cases (functions)", styles["cell"]), para(str(data.function_count), styles["cell"]), para("", styles["cell"])])
    summary_rows.append([para("Run time", styles["cell"]), para(f"{data.duration:.2f} s", styles["cell"]), para("", styles["cell"])])
    story.append(Table(
        [[_pie(counts, styles), _table(summary_rows, [38 * mm, 25 * mm, 20 * mm])]],
        colWidths=[55 * mm, 115 * mm],
        style=TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]),
    ))
    story.append(para(
        "A test case is one test function; parametrized functions run once per "
        "parameter set and each set counts as an execution.",
        styles["muted"],
    ))

    story.append(para("Coverage metrics", styles["h1"]))
    rows = [[para(h, styles["head"]) for h in ("Metric", "Result", "", "Meaning")]]
    for name, value, text in (
        ("Statement", data.statement_percent, "Executable statements run by at least one test."),
        ("Branch", data.branch_percent, "Decision outcomes (jumps) taken, both ways."),
        ("MC/DC", data.mcdc_percent,
         f"{data.mcdc_covered}/{data.mcdc_conditions} conditions with a measured independence pair."),
    ):
        rows.append([
            para(name, styles["cell"]), para(percent_text(value), styles["cell"]),
            _bar(value, 70, 8, PALETTE["passed"] if value >= 100 else PALETTE["error"]),
            para(text, styles["cell"]),
        ])
    story.append(_table(rows, [24 * mm, 20 * mm, 28 * mm, 98 * mm]))
    story.append(Spacer(1, 6))
    rows = [[para(h, styles["head"]) for h in ("Source file", "Statements", "Branches", "MC/DC cond.", "Missed")]]
    for file in data.files:
        mcdc = [r for r in data.decisions if relative_file(r, data.root) == file.path]
        missed = ""
        if file.missing_lines or file.missing_branches:
            missed = f"lines {file.missing_lines}; branches {file.missing_branches}"
        rows.append([
            para(file.path, styles["cell"]),
            para(f"{file.covered_statements}/{file.statements}", styles["cell"]),
            para(f"{file.covered_branches}/{file.branches}", styles["cell"]),
            para(f"{sum(r.covered_count for r in mcdc)}/{sum(len(r.conditions) for r in mcdc)}", styles["cell"]),
            para(missed or "-", styles["cell"]),
        ])
    story.append(_table(rows, [48 * mm, 24 * mm, 22 * mm, 24 * mm, 52 * mm]))

    story.append(para("Results per test group", styles["h1"]))
    story.append(para(
        "Bars: passed (green), failed (red), error (orange), skipped (grey).",
        styles["muted"],
    ))
    rows = [[para(h, styles["head"]) for h in ("Group", "Cases", "Exec.", "Passed", "Failed", "Distribution", "Status")]]
    extra = []
    for index, group in enumerate(data.groups, start=1):
        c = group.counts
        rows.append([
            para(group.name, styles["cell"]), para(str(len(group.tests)), styles["cell"]),
            para(str(group.instance_count), styles["cell"]), para(str(c["passed"]), styles["cell"]),
            para(str(c["failed"] + c["error"]), styles["cell"]), _stacked(c, 60, 8),
            status_para(group.status, styles["cell"]),
        ])
    story.append(_table(rows, [50 * mm, 15 * mm, 15 * mm, 17 * mm, 17 * mm, 34 * mm, 22 * mm], extra=extra))
    story.append(Spacer(1, 4))
    for group in data.groups:
        story.append(para(f"{group.name}: {describe_group(group)}", styles["small"]))

    story.append(para("Test cases by coverage technique", styles["h1"]))
    rows = [[para(h, styles["head"]) for h in ("Technique", "Cases", "Executions", "Meaning")]]
    for name in COVERAGE_TYPES:
        entry = data.coverage_types.get(name, {"functions": 0, "instances": 0})
        rows.append([para(name, styles["cell"]), para(str(entry["functions"]), styles["cell"]),
                     para(str(entry["instances"]), styles["cell"]), para(COVERAGE_TYPES[name], styles["cell"])])
    story.append(_table(rows, [28 * mm, 16 * mm, 20 * mm, 106 * mm]))

    story.append(para("MC/DC analysis", styles["h1"]))
    story.append(para(
        "Every and/or expression is instrumented while the tests run. A condition is "
        "covered when two executions show it taking both values while the decision "
        "outcome flips and every other evaluated condition is unchanged (masking "
        "MC/DC). Vectors: T true, F false, - not evaluated (short-circuit).",
        styles["muted"],
    ))
    if not data.decisions:
        story.append(para("The source files contain no multi-condition decisions.", styles["body"]))
    else:
        rows = [[para(h, styles["head"]) for h in ("Location", "Condition", "Independence pair", "Cov.")]]
        extra = []
        for result in data.decisions:
            location = f"{relative_file(result, data.root)}:{result.decision.line}"
            rows.append([para(location, styles["head"]),
                         para(f"{result.decision.text}  [{result.covered_count}/{len(result.conditions)}]", styles["cell"]),
                         para("", styles["cell"]), para("", styles["cell"])])
            extra.append(("BACKGROUND", (0, len(rows) - 1), (-1, len(rows) - 1), HEAD_BG))
            extra.append(("SPAN", (1, len(rows) - 1), (3, len(rows) - 1)))
            for index, condition in enumerate(result.conditions, start=1):
                if condition.pair:
                    va, vb, oa, ob = condition.pair
                    pair = f"{vector_text(va)} -> {oa}; {vector_text(vb)} -> {ob}"
                else:
                    pair = "none found"
                rows.append([para(f"C{index}", styles["cell"]), para(condition.text, styles["cell"]),
                             para(pair, styles["cell"]), para("yes" if condition.covered else "NO", styles["cell"])])
        story.append(_table(rows, [30 * mm, 78 * mm, 50 * mm, 12 * mm], extra=extra))

    failing = [t for g in data.groups for t in g.tests if t.status in ("failed", "error")]
    story.append(para("Unsuccessful tests", styles["h1"]))
    if not failing:
        story.append(para("None. Every executed test passed.", styles["body"]))
    for test in failing:
        story.extend(_test_flow(test, styles))

    story.append(PageBreak())
    story.append(para("Test case descriptions and results", styles["h1"]))
    story.append(para(
        "Each test case documents its situation, why it exists, the coverage "
        "technique it applies, and its expected result.",
        styles["muted"],
    ))
    for group in data.groups:
        c = group.counts
        story.append(KeepTogether([
            para(f"{group.name} - {LABELS[group.status].upper()}", styles["h2"]),
            _stacked(c, 170 * mm * 0.6, 9),
            para(f"{c['passed']} passed, {c['failed']} failed, {c['error']} errors, {c['skipped']} skipped. "
                 f"{describe_group(group)}", styles["small"]),
            *[para(p, styles["muted"]) for p in group.description[:2]],
        ]))
        for test in group.tests:
            story.append(KeepTogether(_test_flow(test, styles)))

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(MUTED)
        canvas.drawString(20 * mm, 10 * mm, clean(f"{data.title} - test report - {data.generated_at}"))
        canvas.drawRightString(190 * mm, 10 * mm, f"Page {doc.page}")
        canvas.restoreState()

    document = SimpleDocTemplate(
        str(path), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
        topMargin=16 * mm, bottomMargin=18 * mm,
        title=clean(f"{data.title} - test report"), author="qa_tools",
    )
    document.build(story, onFirstPage=footer, onLaterPages=footer)
    return path
