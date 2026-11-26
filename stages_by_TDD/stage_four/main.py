"""Start the Stage Four PyQt6 quiz."""

from __future__ import annotations

import sys
from pathlib import Path

from PyQt6.QtWidgets import QApplication, QMessageBox

from main_window import MainWindow
from question_loader import QuestionDataError, load_questions


DEFAULT_QUESTION_FILE = Path(__file__).resolve().parents[1] / "quiz_questions.json"


def main() -> int:
    """Load the shared bank and show the quiz window."""
    raise NotImplementedError("main is not implemented yet.")


if __name__ == "__main__":
    raise SystemExit(main())
