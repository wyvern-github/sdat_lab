import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from _pytest.outcomes import Failed
from PyQt6.QtWidgets import QApplication


@pytest.fixture(scope="session")
def qapp():
    """One shared QApplication for all GUI tests (offscreen platform)."""
    return QApplication.instance() or QApplication([])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    """Fail a test whose Qt slot raised instead of letting PyQt abort the run.

    PyQt6 terminates the whole process when an exception escapes from a slot
    and ``sys.excepthook`` is the default. While a stage is still being built
    (TDD red phase) that would hide every other result, so the exception is
    captured and reported as an ordinary test failure.
    """
    captured = []
    previous = sys.excepthook
    sys.excepthook = lambda kind, value, _traceback: captured.append((kind, value))
    try:
        outcome = yield
    finally:
        sys.excepthook = previous
    if captured and outcome.excinfo is None:
        kind, value = captured[0]
        outcome.force_exception(
            Failed(f"Unhandled exception in a Qt slot: {kind.__name__}: {value}", pytrace=False)
        )
