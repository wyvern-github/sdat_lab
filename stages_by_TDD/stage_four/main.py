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
    app = QApplication(sys.argv)
    try:
        questions = load_questions(DEFAULT_QUESTION_FILE)
    except QuestionDataError as error:
        message = f"Error loading quiz questions: {error}"
        print(message, file=sys.stderr)
        QMessageBox.critical(None, "Quiz startup error", str(error))
        return 1

    window = MainWindow(questions)
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
