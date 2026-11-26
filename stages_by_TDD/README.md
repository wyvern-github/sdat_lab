# stages_by_TDD

The finished quiz of `../stage_one` ... `../stage_four`, rebuilt **test first**
so the development can be replayed commit by commit. The test suites are the
untouched suites of the four stages; every commit re-runs all of them and
commits the refreshed reports, so stepping through the history shows red tests
turning green.

## How to read the history

```bash
git log --oneline --reverse -- stages_by_TDD     # milestone #0, then every state
git checkout stage2-state3                       # jump to one state (tags below)
open stages_by_TDD/test_reports/README.md        # summary of all four stages
git checkout stages-by-tdd                       # back to the final state
```

* **Milestone #0** (`milestone-0`): all tests, report tooling, run scripts,
  shared question bank and virtual-environment scripts exist. Each module only
  has its signatures (every function raises `NotImplementedError`), so all four
  stages report their tests as failing/error: the baseline of the whole walk.
* **Stage X, state N** (`stageX-stateN`): one development step inside the stage.
  Only the stage under development changes its source; the reports of all four
  stages are regenerated, so higher stages stay red until their turn comes.
* The last state of every stage is fully **PASSED** (100% statement, branch and
  MC/DC coverage). The final commit equals the sources and results of `../stage_four`.

Every state follows red -> green: the tests that the state targets were failing
in the previous commit's report and pass in this one; a few states first add a
deliberately naive implementation ("fake it") that the next state replaces.

| Tag | State |
| --- | --- |
| `milestone-0` | Tests, reports, scripts and function signatures only |
| `stage1-state1` | Question data and a naive answer check (`answer == correct`) |
| `stage1-state2` | Normalised answer checking and scoring |
| `stage1-state3` | Quiz flow with injected input/output |
| `stage1-state4` | Console defaults, `main()` and script entry: Stage One green |
| `stage2-state1` | Naive JSON loader (no validation) |
| `stage2-state2` | Fully validated loader |
| `stage2-state3` | Difficulty weights, weighted score, percentage |
| `stage2-state4` | File-backed `play_quiz` with injected input/output |
| `stage2-state5` | Console defaults, `main()` and script entry: Stage Two green |
| `stage3-state1` | Loader carried over from Stage Two |
| `stage3-state2` | Question pool, shuffling, base weights |
| `stage3-state3` | Adaptive weights and round results |
| `stage3-state4` | Retirement of fast answers and `play_round` |
| `stage3-state5` | Replay loop and `main()`: Stage Three green |
| `stage4-state1` | Loader with topics (bank-wide rules still missing) |
| `stage4-state2` | Bank rules plus session selection, weights and round results |
| `stage4-state3` | Complete `QuizEngine` and statistics aggregation |
| `stage4-state4` | PyQt window and entry point (statistics page missing) |
| `stage4-state5` | Statistics dashboard: Stage Four green |

## Layout

Same as the finished project: `stage_one/` ... `stage_four/` (source, `tests/`,
`run_tests.sh`, `run_quiz.sh`, `setup_venv.sh`), the shared
[`quiz_questions.json`](./quiz_questions.json), the report tooling in
[`qa_tools/`](./qa_tools), the [Testing Guide](./TESTING_GUIDE.md) and the
generated [`test_reports/`](./test_reports/README.md).

```bash
bash setup_all.sh               # create the four virtual environments
bash run_all_tests.sh           # run all suites, regenerate test_reports/
bash stage_two/run_tests.sh     # one stage only
bash stage_one/run_quiz.sh      # start a finished stage's quiz
```

## Notes

* `stage_four/tests/conftest.py` additionally turns an exception raised inside
  a Qt slot into an ordinary test failure. Without it PyQt6 aborts the whole
  process while the window is still incomplete and no report would be written.
* While a stage is incomplete its coverage numbers are not meaningful: a
  function that only raises `NotImplementedError` counts as covered.
