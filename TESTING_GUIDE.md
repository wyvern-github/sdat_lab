# Testing Guide

This guide describes how to design, document, run, and interpret tests in
`sdat_lab`. Each stage has its own test suite and README:

- [Stage One tests](./stage_one/README.md)
- [Stage Two tests](./stage_two/README.md)
- [Stage Three tests](./stage_three/README.md)
- [Stage Four tests](./stage_four/README.md)

Every run of a stage's `run_tests.sh` also produces evidence that is committed
to the repository: [`test_reports/`](./test_reports/README.md).

## Running the suites

Run commands from the repository root. Setup and test scripts change to their
own stage directory:

```bash
bash stage_one/setup_venv.sh      # once per stage (installs requirements.txt)
bash stage_one/run_tests.sh       # single start script of the stage

bash run_all_tests.sh             # all four stages in one go
```

`run_tests.sh` runs every test of the stage, measures coverage, and writes the
reports. The exit code is non-zero when a test fails or a coverage gate is
missed. Options (before the optional `-- <pytest arguments>` part):

| Option | Meaning |
| --- | --- |
| `--no-pdf` | Skip the PDF report. |
| `--min-statement N`, `--min-branch N`, `--min-mcdc N` | Required coverage in percent (default 100 each). |
| `-- tests/test_x.py -k name` | Run a subset; lower the `--min-*` gates because a subset covers less. |

Stage Four uses Python 3.9-compatible `PyQt6==6.7.1` and
`PyQt6-Charts==6.7.0`, and sets `QT_QPA_PLATFORM=offscreen` in its script.

## What each run produces

The shared tooling in [`qa_tools/`](./qa_tools) writes to
`test_reports/<stage>/` (for example `test_reports/stage_four/`):

| File | Content |
| --- | --- |
| `README.md` | Overall verdict, test counts, coverage per file, group table, techniques table, unsuccessful tests. |
| `groups/<test_file>.md` | One Markdown report per test group with every test case, its documentation, and the result of each parameter set. |
| `mcdc_analysis.md` | Every compound decision with the measured MC/DC independence pairs and the tests that supply them. |
| `<stage>_test_report.html` | One self-contained HTML file (inline CSS and SVG): result donut, per-group distribution bars with descriptions, coverage bars, technique table, MC/DC table, and the full description of every test case. |
| `<stage>_test_report.pdf` | The same content as a PDF document. |
| `results.json` | Machine-readable summary used by the report index. |

Overview charts and short plain-language descriptions state how many tests
passed and which did not, for the whole run and for every test group.

## Documenting every test case

Every test function carries a structured docstring. The test run refuses to
start (collection error listing the offenders) when a field is missing or a
coverage type is unknown, so no undocumented test can slip in.

```python
def test_minimum_question_count_boundary(tmp_path, count, accepted):
    """Title: At least five questions are required (4 fails, 5 passes).

    Situation: Files with 0, 1, 4, 5, 6, and 146 questions.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary values around the limit 5: just below (4), on (5), above (6).
    Expected: Fewer than five raise 'at least 5 questions'; five or more load.
    """
```

| Field | Purpose |
| --- | --- |
| `Title` | One-line description shown in the reports. |
| `Situation` | The test situation: input, state, or user action. |
| `Coverage` | Comma-separated technique list (below). |
| `Detail` | Why the test exists and exactly what it covers (decision, condition pair, boundary values); lines starting with `- ` become bullets. |
| `Expected` | The expected result. |

The module docstring of a test file is the description of its test group.

### Coverage techniques

| Tag | Technique | How it is shown |
| --- | --- | --- |
| `STATEMENT` | Every statement runs at least once. | Measured with coverage.py (100% required). |
| `BRANCH` | Every decision takes both outcomes. | Measured with coverage.py branch coverage (100% required). |
| `MCDC` | Modified condition/decision coverage: each condition independently flips a decision. | Measured (see below), 100% required; the docstring names the decision and the condition pair. |
| `BOUNDARY` | Values below, on, and above each limit. | Documented per test; parametrized with readable ids. |
| `EQUIVALENCE` | One representative of every class of inputs, or the whole class. | Documented per test. |
| `INTEGRATION` | Several units or the user interface together. | Documented per test. |

#### How MC/DC is measured

coverage.py has no MC/DC. The test run therefore instruments every `and`/`or`
expression of the stage's source files at import time (`qa_tools/mcdc.py`) and
records which condition values were evaluated together with the decision
outcome, marking short-circuited conditions as not evaluated. A condition is
**covered** when two recorded evaluations form an independence pair: it takes
both values, the outcome flips, and every other evaluated condition is
unchanged (masking MC/DC). `mcdc_analysis.md` lists the vector pairs and the
tests that produce them, e.g. for `A or B` the vectors `FF -> False`,
`T- -> True`, `FT -> True`. Decisions with one condition are covered by
branch coverage; a stage without compound decisions reports `0/0` conditions.
Write code so that `or`/`and` are real boolean decisions: use
`x if y is None else y` instead of `y or x` for defaults, and remove branches
that no input can reach.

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
   Give important parameter cases readable IDs (they appear in the reports).
5. **Assert the result and the relevant side effect.** Check returned values,
   visible feedback, call counts, saved data, or the specific exception. Do
   not accept any exception when the contract requires a particular error.
6. **Check both sides of important thresholds.** Include equality and
   just-below/above cases for timing, minimum counts, percentages, and
   validation limits (4/5/6 questions, 9.99/10.0/10.01 seconds, 12.5% rounding).
7. **Cover every condition of a compound decision.** For `A or B` provide
   the all-false case, a case where only `A` is true, and a case where only
   `B` is true; the MC/DC report shows whether a pair is missing.
8. **Prove the test can detect the problem.** Run it against the change, and
   when practical confirm it fails for the intended reason (for example by
   mutating the boundary operator once). Avoid weakening an assertion just to
   get a green result.
9. **Run the focused test, then the whole stage suite.** Run dependent stage
   regression suites when a shared resource such as `quiz_questions.json`
   changes.

Prefer the Arrange-Act-Assert pattern and descriptive names such as
`test_rejects_missing_topic` or `test_retirement_keeps_five_question_minimum`.
Keep tests independent of execution order, current time, network access, and
the caller's working directory.

## Determinism and test boundaries

- Inject `input_fn` and `output_fn` for terminal behavior; do not use
  interactive input in automated tests. Patch `builtins.input` only to test the
  default console path.
- Inject a clock and shuffle/sample function for timing, ordering, and
  session-selection logic. Do not sleep or assert one uncontrolled random
  order.
- Use temporary JSON files for malformed, missing-field, and boundary cases.
  Do not mutate the shared bank to set up a test.
- Test `if __name__ == "__main__"` blocks with `runpy.run_path`.
- Keep Stage Four quiz rules in the pure-Python engine. Test those rules
  without Qt, then use `PyQt6.QtTest.QTest` for end-to-end widget
  interactions (mouse clicks and key presses). Assert Qt Charts series data,
  axes, and labels in addition to rendering the charts offscreen. Keep a
  reference to the widget that owns a chart view for the whole test.
- Run Stage Four GUI tests on Qt's offscreen platform. Check rendered widgets
  and accessible/text labels without comparing fragile screenshots or exact
  pixels.
- Prefer precise assertions about behavior and errors over tests of internal
  implementation details or trivial constants. Defensive guards that no input
  can reach are tested by patching the collaborator or constant.

## Understanding test results

- **Pass:** the tested behavior matched its assertions for the cases exercised;
  it does not prove unrelated behavior is correct.
- **Assertion failure:** the observed value, feedback, or side effect differed
  from the expected contract. Check the expectation and test setup before
  changing production code.
- **Test error:** setup, collection, import, or execution raised an exception
  before the test completed. Check the traceback and environment; this is not
  the same as an assertion failure.
- **Collection/import error or docstring-policy error:** the test module or a
  dependency could not load, or a test lacks the documentation fields above.
  Confirm the correct stage virtual environment (`setup_venv.sh`) and fix the
  listed test.
- **Coverage gate failure:** all tests passed but a statement, branch, or MC/DC
  requirement is below its minimum. The reports list the missed lines and the
  conditions without an independence pair.

The stage READMEs describe the purpose of each test group; the generated
reports describe every individual test case and its result for a given run.
