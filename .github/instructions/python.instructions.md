---
applyTo: "**/*.py"
---

# Python instructions

- Keep Python code compatible with Python 3.9.
- Use clear names, focused functions, and explicit types where they improve
  clarity. Keep pure quiz rules separate from file, terminal, clock, and random
  number operations.
- Add or update a focused test before changing behavior. Keep tests beside
  their stage in that stage's `tests/` directory. Give every test the
  structured docstring described in `TESTING_GUIDE.md` (`Title`, `Situation`,
  `Coverage`, `Detail`, `Expected`) and keep statement, branch, and MC/DC
  coverage at 100% (each condition of an `and`/`or` decision needs an
  independence pair; use `x if y is None else y` instead of `y or x`).
- Use pytest and the existing stage test runner. Use `tmp_path` for file
  fixtures and mocks or injected functions for input/output.
- Inject or control time and shuffling in Stage 3 and Stage 4 engine tests;
  inject Stage 4 sampling as well. Never use real delays or assertions that
  depend on random order.
- Keep Stage 4 scoring, selection, timing, and adaptive weights independent
  from PyQt6. Each round repeats the same 24-question session, and displayed
  statistics aggregate all completed rounds. Clicking an option submits it
  immediately; feedback remains visible until **Next question** is clicked.
  Keep unselected options grey with white text, limit hover to a subtle grey
  highlight, and color only the selected answer dark green/red by correctness.
  Keep the radio indicator visible and reserve feedback space so the question
  and choices do not move. Fit long question text without shifting the answer
  area, and keep statistics controls in view (900x700 minimum; the statistics
  tabs scroll). The window also accepts A-D to answer and Enter/N for the next
  question. Test UI interaction with `PyQt6.QtTest.QTest` on Qt's offscreen
  platform; assert chart data and accessible/text labels rather than
  pixel-perfect images.
- Stage 4 uses the Python 3.9-compatible `PyQt6==6.7.1` and
  `PyQt6-Charts==6.7.0`; use `stage_four/setup_venv.sh` and
  `stage_four/run_tests.sh` instead of adding Qt dependencies to another stage.
- Treat the shared Stage 4 bank as strict data: each question needs a topic,
  all six topics and their difficulty minimums must remain covered, question
  text must stay unique, and correct-answer labels must stay balanced. Run
  Stage Two and Stage Three regression suites when changing the shared bank.
- Reject invalid input explicitly. Avoid broad exception handling, silent
  defaults, and tests coupled to the current working directory.
- Avoid introducing runtime dependencies when the standard library is
  sufficient.
- For agent-driven changes, read the repository instructions, target stage
  README, tests, and plan; update related test explanations and guidance when
  behavior changes. Do not commit or push without an explicit user request.
- Read `TESTING_GUIDE.md` and the relevant stage README for test intent and
  expected pass/fail interpretation before changing a stage's tests.
