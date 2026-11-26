# Stage Four

Stage Four is a PyQt6 quiz based on the shared
[`../quiz_questions.json`](../quiz_questions.json) bank. It shows a
topic-balanced set of 24 questions (four per topic), records response times,
adapts weights between rounds, and presents cumulative statistics after every
round.

The six bank topics are testing, versioning and release, Git and GitHub, C
programming, software architecture, and programming fundamentals. The last
topic preserves the existing Python/general-programming questions rather than
misclassifying them as architecture or removing them from the shared bank.

## Setup, tests, and launch

From the repository root:

```bash
bash stage_four/setup_venv.sh
bash stage_four/run_tests.sh     # all tests + coverage + reports
bash stage_four/run_quiz.sh
```

The setup pins PyQt6 6.7.1 and PyQt6-Charts 6.7.0, which support the project's
Python 3.9 environment. The test script uses Qt's offscreen platform, so GUI
tests do not require a visible desktop. The launch script loads the question
bank relative to the script and can be run from any working directory.

## Game flow and scoring

Each round contains 24 questions: four from every topic, including at least one
easy, medium, and hard question per topic. "Play again" repeats the same
session, keeping progress at 0-24 for every round. Difficulty scores are 1, 2,
and 3 points for easy, medium, and hard questions. In later rounds, a question
gains one point after a miss or a response taking at least ten seconds. Whole
percentages round halves up (12.5% is shown as 13%).

### Quiz screen

- The start page lists the six topics, the scoring rules, and the keyboard help.
- A header shows the round, the live progress bar (`Answered n of 24`), and the
  points earned so far.
- Above each question, chips show its topic, difficulty, and point value
  (including a `+1 retry bonus` when an earlier miss or slow answer raised it),
  and a live timer turns amber from 10 seconds.
- Clicking an answer submits it immediately; keys `A`-`D` do the same. The
  feedback names the points earned and the time used, or the correct answer and
  the retry bonus after a miss, and warns about slow answers. `Enter` or `N`
  (or the **Next question** button) continues.
- Unselected answers stay grey with white text; only the hovered answer gets a
  subtle lighter-grey background. After submission only the selected answer
  turns dark green (correct) or dark red (incorrect) with white text and a
  visible radio indicator. Feedback has reserved space, so the question and
  choices never move.
- Long questions shrink to fit a centered fixed-height area above the choices.
  The default window is 1100x800 and the minimum 900x700; the statistics tabs
  scroll while **Play again** and **Quit** always stay visible.

### Statistics dashboard

After question 24 the statistics open immediately; they aggregate all completed
rounds. A summary line, an insight line (strongest and weakest topic, accuracy
change since round 1), and six KPI cards (accuracy, weighted score, average
response time, fastest/slowest answer, best streak, rounds) sit above five tabs:

| Tab | Content |
| --- | --- |
| Overview | Accuracy donut, accuracy by difficulty, accuracy by topic. |
| Topics | Stacked correct/incorrect answers per topic plus a table with accuracy and average time. |
| Timing | Response time of every answer in the latest round with the 10-second slow line and the average, average time by topic and by difficulty. |
| Rounds | Accuracy and weighted score per round, cumulative points, and a per-round table. |
| Review | Every question missed at least once with its correct answer, and the five slowest questions. |

"Play again" starts the next round; it is only reachable once the current
round's statistics are shown.

The pure-Python engine is in `quiz_engine.py`; it does not depend on Qt and
produces all statistics (`build_game_statistics`). `question_loader.py`
validates the full bank, including required topics, difficulty coverage,
unique question text, and answer-label balance.

## Tests and reports

`run_tests.sh` is the single start script. One run executes every test, measures
statement, branch, and MC/DC coverage (100% each is required), and writes the
reports to [`../test_reports/stage_four/`](../test_reports/stage_four/README.md):
Markdown per test group, an MC/DC analysis, and a single-file HTML and PDF
report with the description of every test case. See the
[Testing Guide](../TESTING_GUIDE.md) for the test-documentation format.

| Test group | Unit under test | What it verifies |
| --- | --- | --- |
| `test_question_loader.py` | `load_questions` | File and JSON errors, every field rule with MC/DC pairs, and the whole-bank limits (140 questions, 20 per topic, 5 per topic and difficulty, A-D balance), each one below, on, and above the limit. |
| `test_quiz_engine.py` | `quiz_engine` | Session selection and sampler safety checks, the 24-question round rule, adaptive weights around 10 seconds, strict time validation (four-condition MC/DC), the engine life cycle, and every statistic used by the charts. |
| `test_statistics_widget.py` | `StatisticsWidget` | KPI cards, series data, axes, tables, and labels of every chart, single and multi-round cases, and offscreen rendering of every tab. |
| `test_main_window.py` | `MainWindow`, `main` | Real mouse and keyboard interaction: answer colours and stable layout, feedback and timer boundaries, retry bonus, shortcuts, long-question fitting, two-round replay, minimum-size controls, error states, and the entry point. |

GUI tests assert visible state (texts, colours, geometry, chart data) and never
compare screenshots or pixels.
