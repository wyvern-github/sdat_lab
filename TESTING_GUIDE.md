# Testing Guide

This guide describes how to design, run, and interpret tests in `sdat_lab`.
Each stage has its own test suite and README:

- [Stage One tests](./stage_one/README.md)
- [Stage Two tests](./stage_two/README.md)
- [Stage Three tests](./stage_three/README.md)
- [Stage Four tests](./stage_four/README.md)

## Building a useful test

1. **Start from an observable requirement.** State what a caller or player
   should see, not which private helper the implementation happens to use.
2. **Name the risk that motivates the test.** For example: malformed input
   could crash the quiz, round progress could miscount answers, or a question
   file could resolve differently when launched from another directory.
3. **Set up only the necessary data.** Use a small fixture for local behavior,
   `tmp_path` for file cases, and focused fakes for external dependencies.
   Keep fixtures readable; a test should make its condition obvious.
4. **Exercise one behavior or a closely related boundary.** Use
   `pytest.mark.parametrize` when several values should follow the same rule.
   Give important parameter cases readable IDs.
5. **Assert the result and the relevant side effect.** Check returned values,
   visible feedback, call counts, saved data, or the specific exception. Do
   not accept any exception when the contract requires a particular error.
6. **Check both sides of important thresholds.** Include equality and
   just-below/above cases for timing, minimum counts, percentages, and
   validation limits.
7. **Prove the test can detect the problem.** Run it against the change, and
   when practical confirm it fails for the intended reason before fixing the
   implementation. Avoid weakening an assertion just to get a green result.
8. **Run the focused test, then the whole stage suite.** Run dependent stage
   regression suites when a shared resource such as `quiz_questions.json`
   changes.

Prefer the Arrange–Act–Assert pattern and descriptive names such as
`test_rejects_missing_topic` or
`test_retirement_keeps_five_question_minimum`. Keep tests independent of
execution order, current time, network access, and the caller's working
directory.

## Determinism and test boundaries

- Inject `input_fn` and `output_fn` for terminal behavior; do not use
  interactive input in automated tests.
- Inject a clock and shuffle/sample function for timing, ordering, and
  session-selection logic. Do not sleep or assert one uncontrolled random
  order.
- Use temporary JSON files for malformed, missing-field, and boundary cases.
  Do not mutate the shared bank to set up a test.
- Keep Stage Four quiz rules in the pure-Python engine. Test those rules
  without Qt, then use `PyQt6.QtTest.QTest` for a small number of end-to-end
  widget interactions. Assert Qt Charts series data and labels in addition to
  rendering the charts offscreen. Verify that clicking an answer submits it,
  feedback and next-question controls behave correctly, and long prompts fit
  without displacing choices.
- Run Stage Four GUI tests on Qt's offscreen platform. Check rendered widgets
  and accessible/text labels without comparing fragile screenshots or exact
  pixels.
- Prefer precise assertions about behavior and errors over tests of internal
  implementation details or trivial constants.

## Understanding test results

- **Pass:** the tested behavior matched its assertions for the cases exercised;
  it does not prove unrelated behavior is correct.
- **Assertion failure:** the observed value, feedback, or side effect differed
  from the expected contract. Check the expectation and test setup before
  changing production code.
- **Test error:** setup, collection, import, or execution raised an exception
  before the test completed. Check the traceback and environment; this is not
  the same as an assertion failure.
- **Collection/import error:** the test module or a dependency could not load.
  Confirm the correct stage virtual environment and run its setup script if
  required.

The stage-specific READMEs below explain why each test exists, what it
evaluates, and what its pass or failure means.

## Running the suites

Run commands from the repository root. Setup and test scripts change to their
own stage directory:

```bash
bash stage_one/setup_venv.sh
bash stage_one/run_tests.sh

bash stage_two/setup_venv.sh
bash stage_two/run_tests.sh

bash stage_three/setup_venv.sh
bash stage_three/run_tests.sh

bash stage_four/setup_venv.sh
bash stage_four/run_tests.sh
```

Stage Four uses Python 3.9-compatible `PyQt6==6.7.1` and
`PyQt6-Charts==6.7.0`, and sets `QT_QPA_PLATFORM=offscreen` in its test script.
To run a focused test, use the target stage's interpreter, for example:

```bash
cd stage_four
.venv/bin/python -m pytest -q tests/test_quiz_engine.py
```

The Stage Four UI update was verified with **37 passed**. The previously
verified Stage One, Two, and Three baselines were **63**, **82**, and **51
passed**, respectively. Re-run the relevant suite after changing code; these
counts are a reference, not a required test count.
