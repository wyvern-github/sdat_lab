import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PyQt6.QtWidgets import QApplication


@pytest.fixture(scope="session")
def qapp():
    """One shared QApplication for all GUI tests (offscreen platform)."""
    return QApplication.instance() or QApplication([])
