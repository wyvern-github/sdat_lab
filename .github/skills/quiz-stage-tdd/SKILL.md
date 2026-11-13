---
name: quiz-stage-tdd
description: Use when implementing or changing a quiz stage in this repository; guides stage-aware test-driven development and verification.
---

# Quiz stage TDD workflow

Use this workflow for changes to the quiz stages. Read `QUIZ_PROJECT.md` and
the plan for the target stage before editing. Keep the implementation and
tests within that stage unless a requirement explicitly calls for a shared
resource.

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

Prefer direct tests of pure logic. For interaction tests, inject input/output
and assert questions are presented once with the required feedback. For loader
errors, assert the specific failure rather than accepting any exception.

## Verification

From the repository root, initialize and test only the target stage:

```bash
bash stage_two/setup_venv.sh
bash stage_two/run_tests.sh
```

Replace `stage_two` with `stage_one` or `stage_three` as appropriate. For a
focused test, use that stage's virtual-environment Python, for example:

```bash
stage_two/.venv/bin/python -m pytest -q stage_two/tests/test_question_loader.py
```

Before finishing, run the complete target-stage suite and report any
requirements that remain unmet. Do not claim a behavior is verified unless its
test or other direct validation was run.
