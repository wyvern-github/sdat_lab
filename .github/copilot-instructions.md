# Repository instructions

## Project requirements

- Treat [`QUIZ_PROJECT.md`](../QUIZ_PROJECT.md) as the functional source of
  truth. Follow its stage-specific requirements and definition of done.
- Keep each stage self-contained in `stage_one/`, `stage_two/`, `stage_three/`,
  and `stage_four/`. Do not change an earlier stage to implement a later
  stage's behavior.
- Stage Four uses a pure-Python quiz engine behind a PyQt6 interface. Keep Qt
  out of its scoring, selection, timing, and adaptive-weight logic. Each round
  repeats the same 24 questions; statistics aggregate all completed rounds.
- Stage Four answer selection submits immediately; feedback is visible before
  the player advances with **Next question**. Keep unselected options grey
  with white text; use only a subtle grey hover highlight, and color only the
  selected answer dark green/red with white text based on correctness. Keep
  the radio indicator visible and reserve feedback space so the question and
  choices do not move. Fit long questions in their centered area and keep
  statistics controls visible at the minimum window size (900x700; the
  default is 1100x800 and the statistics tabs scroll). Answers can also be given
  with the keys A-D and the next question opened with Enter or N.
- The Stage Four scope and approved six-topic/24-question session are recorded
  in `plans/03-stage-four.md`; the shared question-bank schema is described in
  `stage_four/README.md`.
- If the brief and current implementation disagree, identify the discrepancy
  and preserve the brief's intended behavior rather than silently changing the
  requirements.

## Development workflow

- Before editing, read these repository instructions, the target stage README
  and tests, and its plan. Keep an agent's changes limited to the requested
  stage and update its test descriptions when behavior changes.
- Use test-driven development: write and run a focused failing test before
  implementing each behavior, then refactor with tests passing.
- Do not commit or push unless the user explicitly requests it.
- Keep game rules independently testable and terminal input/output at the
  interaction boundary.
- Use the existing per-stage test setup and test runner. The current
  environments use pytest; avoid adding runtime dependencies unless a
  requirement calls for them. Test tooling (`coverage`, `reportlab`) is listed
  in each stage's `requirements.txt` and implemented once in `qa_tools/`.
- Every test function needs the structured docstring (`Title`, `Situation`,
  `Coverage`, `Detail`, `Expected`; see `TESTING_GUIDE.md`); the test run
  rejects undocumented tests. Keep 100% statement, branch, and MC/DC coverage:
  give each condition of a compound decision an independence pair, test limits
  below, on, and above, and use `x if y is None else y` rather than `y or x`
  for defaults.
- A stage's `run_tests.sh` is its single start script: it runs all tests and
  regenerates `test_reports/<stage>/` (Markdown, HTML, PDF). After behavior
  changes, rerun it so the committed reports match the code.
- Keep code compatible with Python 3.9, the available environment. Stage Four
  pins `PyQt6==6.7.1` and `PyQt6-Charts==6.7.0`; install and test it through
  its stage scripts.
- In tests, use temporary files and controlled input, time, and randomness.
  Avoid real sleeps, interactive input, and dependence on the caller's working
  directory.
- For Stage Four GUI tests, use `PyQt6.QtTest.QTest` and the offscreen Qt
  platform configured by `stage_four/run_tests.sh`; do not add a plotting or
  pytest-Qt dependency without a requirement.
- When changing the shared `quiz_questions.json`, run Stage Two, Stage Three,
  and Stage Four regression tests. Stage Four additionally requires unique
  questions, all six topics, bank/topic/difficulty minimums, and balanced
  correct-answer labels.

## Per-stage commands

Run commands from the repository root; the scripts locate their own stage
directory:

```bash
bash stage_one/setup_venv.sh
bash stage_one/run_tests.sh

bash stage_two/setup_venv.sh
bash stage_two/run_tests.sh

bash stage_three/setup_venv.sh
bash stage_three/run_tests.sh

bash stage_four/setup_venv.sh
bash stage_four/run_tests.sh
bash stage_four/run_quiz.sh

bash run_all_tests.sh   # every stage, all reports
```

Read `TESTING_GUIDE.md` and the README beside each stage's tests for test
design and individual test intent. Read `plans/00-guidance-and-testing.md`,
`plans/01-stage-two.md`, `plans/02-stage-three.md`, and
`plans/03-stage-four.md` for the staged implementation plans.
