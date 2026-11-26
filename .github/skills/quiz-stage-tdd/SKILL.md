---
name: quiz-stage-tdd
description: Use when implementing or changing a quiz stage in this repository; guides stage-aware test-driven development and verification.
---

# Quiz stage TDD workflow

Use this workflow for changes to the quiz stages. Read `TESTING_GUIDE.md`,
the target stage README, `QUIZ_PROJECT.md`, and the plan for the target stage
before editing. Keep the implementation and tests within that stage unless a
requirement explicitly calls for a shared resource.

## Red-green-refactor

1. Select one small requirement or milestone.
2. Add a focused test for its observable behavior before implementation.
3. Run that test and confirm it fails for the expected reason.
4. Implement the smallest change that satisfies the requirement.
5. Run the focused test, then the complete stage suite.
6. Refactor only while tests pass, and rerun the suite afterward.

Do not implement the whole stage first and add tests afterward. Do not weaken
or remove a test merely to make a failing implementation pass.

## Test by responsibility

- **Stage 1:** answer normalization, scoring, question flow, feedback, and
  invalid input handling.
- **Stage 2:** JSON loading and strict validation, difficulty weights,
  weighted totals and percentage, and file-backed game flow. Use temporary
  question files.
- **Stage 3:** question order, timing, per-round outcomes, average-time
  eligibility, the five-question pool minimum, adaptive weights, replay, and
  per-round scoring. Control the clock and shuffle dependency in tests.
- **Stage 4:** the six-topic 24-question selector, strict shared-bank
  validation, adaptive scoring, cumulative statistics across repeated
  24-question rounds, and PyQt6 interaction. Answer clicks submit immediately;
  feedback stays until **Next question** advances. Unselected answers stay
  grey/white; hovering subtly lightens only the hovered answer, while the
  selected answer alone turns dark green/red by correctness. Keep its radio
  indicator visible and reserve feedback space so the question and choices
  do not move. Fit long prompts inside their centered area, and keep statistics
  controls visible at the minimum window size. Test the pure engine without
  Qt; use `PyQt6.QtTest.QTest` and an offscreen Qt platform for widget flow,
  chart data/rendering, and control visibility.

Every test needs the structured docstring (`Title`, `Situation`, `Coverage`,
`Detail`, `Expected`) from `TESTING_GUIDE.md`, tagged with the techniques it
applies (`STATEMENT`, `BRANCH`, `MCDC`, `BOUNDARY`, `EQUIVALENCE`,
`INTEGRATION`). The run enforces 100% statement, branch, and MC/DC coverage, so
add an independence pair for each condition of a compound decision and test
every limit below, on, and above.

Prefer direct tests of pure logic. For interaction tests, inject input/output
and assert questions are presented once with the required feedback. For loader
errors, assert the specific failure rather than accepting any exception.

## Verification

From the repository root, initialize and test the target stage:

```bash
bash stage_four/setup_venv.sh
bash stage_four/run_tests.sh
```

Replace `stage_four` with `stage_one`, `stage_two`, or `stage_three` as
appropriate. Stage Four pins Python 3.9-compatible `PyQt6==6.7.1` and
`PyQt6-Charts==6.7.0`. For a focused test, use that stage's virtual-environment
Python, for example:

```bash
cd stage_four
.venv/bin/python -m pytest -q tests/test_quiz_engine.py
```

`run_tests.sh` also regenerates `test_reports/<stage>/` (Markdown, HTML, PDF).
Before finishing, run the complete target-stage suite, check the coverage
summary, and report any requirements that remain unmet. When changing `quiz_questions.json`, run
Stage Two and Stage Three regression suites as well. Do not claim a behavior is
verified unless its test or other direct validation was run.

When modifying behavior, update the corresponding stage README's test
explanations and relevant repository instructions/skill. Do not commit or push
unless the user explicitly requests it.
