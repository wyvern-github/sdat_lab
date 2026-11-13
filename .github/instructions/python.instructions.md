---
applyTo: "**/*.py"
---

# Python instructions

- Keep Python code compatible with Python 3.9.
- Use clear names, focused functions, and explicit types where they improve
  clarity. Keep pure quiz rules separate from file, terminal, clock, and random
  number operations.
- Add or update a focused test before changing behavior. Keep tests beside
  their stage in that stage's `tests/` directory.
- Use pytest and the existing stage test runner. Use `tmp_path` for file
  fixtures and mocks or injected functions for input/output.
- Inject or control time and shuffling in Stage 3 and Stage 4 engine tests;
  inject Stage 4 sampling as well. Never use real delays or assertions that
  depend on random order.
- Keep Stage 4 scoring, selection, timing, and retirement independent from
  PyQt6. Test UI interaction with `PyQt6.QtTest.QTest` on Qt's offscreen
  platform; use accessible/text labels and stable data assertions rather than
  pixel-perfect images.
- Stage 4 uses the Python 3.9-compatible `PyQt6==6.7.1`; use
  `stage_four/setup_venv.sh` and `stage_four/run_tests.sh` instead of adding
  Qt dependencies to another stage.
- Treat the shared Stage 4 bank as strict data: each question needs a topic,
  all six topics and their difficulty minimums must remain covered, question
  text must stay unique, and correct-answer labels must stay balanced. Run
  Stage Two and Stage Three regression suites when changing the shared bank.
- Reject invalid input explicitly. Avoid broad exception handling, silent
  defaults, and tests coupled to the current working directory.
- Avoid introducing runtime dependencies when the standard library is
  sufficient.
- Read `TESTING_GUIDE.md` and the relevant stage README for test intent and
  expected pass/fail interpretation before changing a stage's tests.
