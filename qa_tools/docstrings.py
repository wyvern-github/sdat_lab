"""Parse and validate the structured docstring every test case must carry."""

from __future__ import annotations

import inspect
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional

COVERAGE_TYPES: Dict[str, str] = {
    "STATEMENT": "Executes every statement of the unit under test at least once.",
    "BRANCH": "Takes both the true and the false outcome of a decision.",
    "MCDC": (
        "Modified condition/decision coverage: shows that one condition "
        "independently changes the decision outcome (an independence pair)."
    ),
    "BOUNDARY": "Exercises values on, just below, and just above a limit.",
    "EQUIVALENCE": "Represents a whole class of inputs that must behave alike.",
    "INTEGRATION": "Exercises several units or the user interface together.",
}

REQUIRED_FIELDS = ("Title", "Situation", "Coverage", "Detail", "Expected")
_FIELD_RE = re.compile(r"^(Title|Situation|Coverage|Detail|Expected):[ \t]*(.*)$")


@dataclass
class DocInfo:
    """Structured content of one test docstring (bullets start with '- ')."""

    title: str = ""
    situation: List[str] = field(default_factory=list)
    coverage: List[str] = field(default_factory=list)
    detail: List[str] = field(default_factory=list)
    expected: List[str] = field(default_factory=list)
    problems: List[str] = field(default_factory=list)


def _blocks(lines: List[str]) -> List[str]:
    """Join wrapped lines into paragraphs; every '- ' line starts a bullet."""
    blocks: List[str] = []
    current = ""
    for raw in lines:
        line = raw.strip()
        if not line:
            if current:
                blocks.append(current)
            current = ""
        elif line.startswith("- "):
            if current:
                blocks.append(current)
            current = line
        else:
            current = f"{current} {line}" if current else line
    if current:
        blocks.append(current)
    return blocks


def parse_docstring(doc: Optional[str]) -> DocInfo:
    """Return the parsed docstring and every policy problem found in it."""
    parsed = DocInfo()
    if not doc or not doc.strip():
        parsed.problems.append("missing docstring")
        return parsed

    raw_fields: Dict[str, List[str]] = {}
    current: Optional[str] = None
    for line in inspect.cleandoc(doc).splitlines():
        match = _FIELD_RE.match(line)
        if match:
            current = match.group(1)
            raw_fields[current] = [match.group(2)]
        elif current is not None:
            raw_fields[current].append(line)

    for name in REQUIRED_FIELDS:
        if name not in raw_fields or not any(l.strip() for l in raw_fields[name]):
            parsed.problems.append(f"missing field '{name}:'")

    parsed.title = " ".join(l.strip() for l in raw_fields.get("Title", []) if l.strip())
    parsed.situation = _blocks(raw_fields.get("Situation", []))
    parsed.detail = _blocks(raw_fields.get("Detail", []))
    parsed.expected = _blocks(raw_fields.get("Expected", []))
    coverage_text = " ".join(raw_fields.get("Coverage", []))
    parsed.coverage = [
        token.strip().upper().replace("/", "").replace("-", "")
        for token in re.split(r"[,;]", coverage_text)
        if token.strip()
    ]
    for token in parsed.coverage:
        if token not in COVERAGE_TYPES:
            parsed.problems.append(f"unknown coverage type '{token}'")
    return parsed
