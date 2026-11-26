"""Measure MC/DC by instrumenting boolean decisions of the source modules.

Every ``and`` / ``or`` expression (a *decision*) is rewritten at import time so
that the evaluated value of each atomic *condition* is recorded together with
the decision outcome. Short-circuited conditions are recorded as "not
evaluated". A condition is covered when two recorded evaluations form an
independence pair (masking MC/DC): the condition has both values, the decision
outcome differs, and every other condition is either equal in both evaluations
or was not evaluated in at least one of them.
"""

from __future__ import annotations

import ast
import builtins
import importlib.abc
import importlib.machinery
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

Vector = Tuple[Optional[bool], ...]


@dataclass
class Decision:
    """One boolean decision with two or more atomic conditions."""

    key: int
    file: str
    line: int
    text: str
    conditions: List[str]
    observations: Dict[Tuple[Vector, bool], Set[str]] = field(default_factory=dict)


@dataclass
class ConditionResult:
    """MC/DC status of one condition and the evidence for it."""

    text: str
    covered: bool
    pair: Optional[Tuple[Vector, Vector, bool, bool]] = None
    tests: Tuple[Set[str], Set[str]] = (set(), set())


@dataclass
class DecisionResult:
    decision: Decision
    conditions: List[ConditionResult]

    @property
    def covered_count(self) -> int:
        return sum(1 for item in self.conditions if item.covered)

    @property
    def outcomes_seen(self) -> Set[bool]:
        return {outcome for (_vector, outcome) in self.decision.observations}


class Recorder:
    """Collects condition vectors; installed as ``builtins.__mcdc__``."""

    def __init__(self) -> None:
        self.decisions: Dict[int, Decision] = {}
        self._by_location: Dict[Tuple[str, int, int, str], int] = {}
        self._current: Dict[int, List[Optional[bool]]] = {}
        self.current_test = ""

    def register(
        self, file: str, line: int, column: int, text: str, conditions: List[str]
    ) -> int:
        location = (file, line, column, text)
        if location in self._by_location:
            return self._by_location[location]
        key = len(self.decisions)
        self.decisions[key] = Decision(key, file, line, text, conditions)
        self._by_location[location] = key
        return key

    def c(self, key: int, index: int, value):
        if index == 0:
            self._current[key] = [None] * len(self.decisions[key].conditions)
        self._current[key][index] = bool(value)
        return value

    def d(self, key: int, value):
        vector = tuple(self._current.pop(key, [None] * len(self.decisions[key].conditions)))
        entry = self.decisions[key].observations.setdefault((vector, bool(value)), set())
        if self.current_test:
            entry.add(self.current_test)
        return value


class _Instrumenter(ast.NodeTransformer):
    def __init__(self, recorder: Recorder, file: str) -> None:
        self.recorder = recorder
        self.file = file

    def visit_BoolOp(self, node: ast.BoolOp):  # noqa: N802 (ast API)
        atoms: List[ast.expr] = []
        self._collect(node, atoms)
        key = self.recorder.register(
            self.file,
            node.lineno,
            node.col_offset,
            ast.unparse(node),
            [ast.unparse(atom) for atom in atoms],
        )
        counter = [0]
        wrapped = self._wrap(node, key, counter)
        call = ast.Call(
            func=_attr("d"),
            args=[ast.Constant(key), wrapped],
            keywords=[],
        )
        return ast.copy_location(call, node)

    def _collect(self, node: ast.expr, atoms: List[ast.expr]) -> None:
        if isinstance(node, ast.BoolOp):
            for value in node.values:
                self._collect(value, atoms)
        else:
            atoms.append(node)

    def _wrap(self, node: ast.expr, key: int, counter: List[int]) -> ast.expr:
        if isinstance(node, ast.BoolOp):
            node.values = [self._wrap(value, key, counter) for value in node.values]
            return node
        inner = self.visit(node)  # nested decisions inside an atom (e.g. call args)
        call = ast.Call(
            func=_attr("c"),
            args=[ast.Constant(key), ast.Constant(counter[0]), inner],
            keywords=[],
        )
        counter[0] += 1
        return ast.copy_location(call, node)


def _attr(name: str) -> ast.expr:
    return ast.Attribute(
        value=ast.Name(id="__mcdc__", ctx=ast.Load()), attr=name, ctx=ast.Load()
    )


class _InstrumentedLoader(importlib.machinery.SourceFileLoader):
    recorder: Recorder

    def get_code(self, fullname):  # bypass bytecode caches on purpose
        path = self.get_filename(fullname)
        tree = ast.parse(self.get_data(path), path)
        tree = _Instrumenter(self.recorder, path).visit(tree)
        ast.fix_missing_locations(tree)
        return compile(tree, path, "exec", dont_inherit=True)


class _Finder(importlib.abc.MetaPathFinder):
    def __init__(self, names: Iterable[str], recorder: Recorder) -> None:
        self.names = set(names)
        self.recorder = recorder

    def find_spec(self, fullname, path=None, target=None):
        if fullname not in self.names:
            return None
        spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        if spec is None or not isinstance(
            spec.loader, importlib.machinery.SourceFileLoader
        ):
            return spec
        loader_class = type("Loader", (_InstrumentedLoader,), {"recorder": self.recorder})
        spec.loader = loader_class(fullname, spec.origin)
        return spec


def install(module_names: Iterable[str]) -> Recorder:
    """Instrument the named top-level modules on their next import."""
    recorder = Recorder()
    builtins.__mcdc__ = recorder  # type: ignore[attr-defined]
    for name in module_names:
        sys.modules.pop(name, None)
    sys.meta_path.insert(0, _Finder(module_names, recorder))
    return recorder


def uninstall() -> None:
    sys.meta_path[:] = [f for f in sys.meta_path if not isinstance(f, _Finder)]
    if hasattr(builtins, "__mcdc__"):
        del builtins.__mcdc__  # type: ignore[attr-defined]


def _is_pair(first: Tuple[Vector, bool], second: Tuple[Vector, bool], index: int) -> bool:
    (vector_a, outcome_a), (vector_b, outcome_b) = first, second
    if outcome_a == outcome_b:
        return False
    if vector_a[index] is None or vector_b[index] is None:
        return False
    if vector_a[index] == vector_b[index]:
        return False
    for other, (value_a, value_b) in enumerate(zip(vector_a, vector_b)):
        if other == index or value_a is None or value_b is None:
            continue
        if value_a != value_b:
            return False
    return True


def analyse(recorder: Recorder) -> List[DecisionResult]:
    """Return MC/DC results for every instrumented decision."""
    results: List[DecisionResult] = []
    for decision in sorted(
        recorder.decisions.values(), key=lambda item: (item.file, item.line)
    ):
        observed = sorted(
            decision.observations, key=lambda item: (item[1], str(item[0]))
        )
        conditions: List[ConditionResult] = []
        for index, text in enumerate(decision.conditions):
            found = None
            for first_pos, first in enumerate(observed):
                for second in observed[first_pos + 1:]:
                    if _is_pair(first, second, index):
                        found = (first, second)
                        break
                if found:
                    break
            if found:
                first, second = found
                conditions.append(
                    ConditionResult(
                        text,
                        True,
                        (first[0], second[0], first[1], second[1]),
                        (decision.observations[first], decision.observations[second]),
                    )
                )
            else:
                conditions.append(ConditionResult(text, False))
        results.append(DecisionResult(decision, conditions))
    return results


def relative_file(result: DecisionResult, root: Path) -> str:
    try:
        return str(Path(result.decision.file).resolve().relative_to(root.resolve()))
    except ValueError:
        return result.decision.file
