# Stage Four Implementation Plan

## Status

**Implementation complete.** The checklists and execution log below record
the delivered work and verification.

### Approved scope adjustment

The existing bank contained 70 Python/general-programming questions that did
not accurately fit the five proposed Stage Four topics. The user approved
adding `programming_fundamentals` as a sixth topic and increasing each session
to 24 questions (four per topic), preserving those existing questions without
mislabeling them.

### Approved round and statistics update

The user approved keeping every round at 24 questions by repeating the same
selected session, rather than retiring questions between rounds. Adaptive
weights still use each question's immediately previous answer. The UI now
opens cumulative statistics as soon as a round completes; **Play again**
starts the next round. The progress bar remains visible, advances from 0 to 24,
and is full on the statistics page. The graphs use PyQt6 Charts.

## Goal and scope

Create a PyQt6 quiz interface with final statistics and graphs, while extending
the shared question bank from its original 70 questions to at least 140 unique
questions. Carry forward multi-round timing and adaptive weights while keeping
each round at 24 questions and aggregating results across rounds.

## Proposed question-bank targets

- Add a `topic` field to every question in the shared
  `quiz_questions.json`; keep the existing question, options,
  `correct_answer`, and difficulty fields.
- Use these topic values: `testing`, `versioning_release`, `git_github`,
  `c_programming`, `software_architecture`, and the approved
  `programming_fundamentals` topic for the existing Python/general-programming
  questions.
- Require at least 20 questions per topic and at least five questions at each
  difficulty (`easy`, `medium`, `hard`) within every topic.
- Require at least 140 unique question texts overall. Audit and categorize the
  existing bank before writing new questions, then add enough questions to
  meet both the topic and total targets.
- Balance correct-answer labels across A-D and check for duplicate questions,
  ambiguous wording, implausible distractors, and incorrect technical claims.
- Keep Stage Four's loader strict about the topic field. Confirm Stage Two and
  Stage Three continue to load the expanded shared data.

## Proposed user experience

- Each game selects a balanced 24-question set from the bank: four per topic,
  with at least one question at each difficulty per topic and no duplicate
  question in a session. Every round repeats this set, keeping the progress
  range at 0–24.
- Present one question at a time with four selectable answers, a submit
  control, correctness feedback, and round progress.
- Measure response time from question display through answer submission.
- After each round, immediately show cumulative statistics and offer **Play
  again**. Include:
  - a pie chart for overall correct/incorrect answers;
  - a topic chart comparing correct and incorrect answers;
  - a chart of cumulative earned and maximum weighted points by round.
- Include text summaries and readable chart labels so results are not
  communicated by color alone.

## Proposed Stage Four structure

- `stage_four/question_loader.py`: load and validate the shared JSON data,
  including topic values and bank requirements.
- `stage_four/quiz_engine.py`: implement the session, round, timing, scoring,
  and adaptive-weight rules without Qt imports or terminal I/O.
- `stage_four/main_window.py`: PyQt6 question flow, progress, feedback, and
  replay/end-of-game navigation.
- `stage_four/statistics_widget.py`: Qt Charts backed by testable summary
  data.
- `stage_four/main.py`: initialize `QApplication`, load questions, and launch
  the window.
- `stage_four/tests/`: question-bank, engine, GUI-flow, and statistics tests.
- Add per-stage setup, test, and launch scripts. Pin a PyQt6 release only
  after confirming it supports the available Python and macOS environment.

Keep Stage Four independently runnable. Use Stage Three as the behavioral
reference, but do not import its terminal quiz loop into the GUI.

## Work plan

### 1. Audit and expand the question bank

- [x] Audit current questions, tag each with a topic, and measure topic and
  difficulty counts.
- [x] Write questions to fill topic/difficulty gaps and reach at least 140
  total.
- [x] Add bank-level tests for schema, question uniqueness, total count, topic
  minimums, difficulty coverage, and answer-label balance.
- [x] Review all new questions for factual correctness and one unambiguous
  correct answer.

### 2. Implement the Stage Four engine

- [x] Define data records for questions, answers, elapsed time, round score,
  and topic.
- [x] Add a topic-balanced 24-question selector with injectable randomness.
- [x] Add shuffled 24-question rounds, timing, replay, and adaptive difficulty
  weights.
- [x] Keep engine operations independent of widgets and test them with a fake
  clock and deterministic selection/shuffle functions.

### 3. Build the PyQt6 quiz interface

- [x] Add the start, centered question, feedback, 0–24 progress, and replay
  views.
- [x] Prevent submitting without a selected answer and prevent duplicate
  submissions for one question.
- [x] Connect UI actions to the engine; keep scoring and adaptive behavior out
  of widget event handlers.
- [x] Handle question-file and startup errors visibly rather than starting
  with partial or default data.

### 4. Add final statistics and graphs

- [x] Aggregate answers by topic and scores by round from recorded engine
  results.
- [x] Display cumulative text statistics and overall-accuracy, topic-result,
  and cumulative-score charts after each round.
- [x] Test graph input data and labels independently; render widgets offscreen
  without brittle pixel-by-pixel assertions.

### 5. Verify, document, and deliver

- [x] Use a headless Qt platform for automated GUI tests and PyQt6's Qt test
  tools to exercise user interactions.
- [x] Test engine edge cases: invalid answers, slow or missed answers, repeated
  24-question rounds, cumulative statistics, and replay.
- [x] Run the complete Stage Four suite and smoke-test launch from the stage
  directory and an unrelated working directory.
- [x] Run Stage Two and Stage Three regression suites against the expanded
  shared question bank.
- [x] Document setup, launch, question selection, and final statistics in a
  Stage Four README.
- [x] Record the implementation commit(s), test results, and any deviations
  from this plan in the execution log.

## Definition of done

- The question bank contains at least 140 unique, validated questions and
  meets every topic and difficulty minimum. The delivered bank contains 146.
- Stage Four launches a PyQt6 quiz with balanced, repeated 24-question rounds.
- Final textual statistics and charts agree with recorded answers and
  cumulative weighted scores.
- GUI tests run offscreen; engine and bank tests are deterministic.
- Stage Four works on the supported Python/macOS environment, and Stage Two
  and Three still pass their tests.

## Execution log

| Date | Milestone | Test/verification result | Commit |
| --- | --- | --- | --- |
| 2026-11-13 | Bank categorized and expanded; six-topic, 24-question scope approved | 146 unique questions; topic minima met; answer-label counts 37/37/36/36 | `a0b6a5b` |
| 2026-11-13 | Engine, PyQt6 UI, charts, scripts, tests, and README implemented | Stage Four: 37 passed; Stage One: 63 passed; Stage Two: 82 passed; Stage Three: 51 passed; Python 3.9.6 / PyQt6 6.7.1 | `a0b6a5b` |
| 2026-11-13 | Updated round progress, immediate statistics, cumulative Qt Charts, and fixed 24-question replay | Stage Four: 36 passed; offscreen screenshots reviewed; PyQt6 6.7.1 / PyQt6-Charts 6.7.0 | Not committed (user requested no commit/push) |
| 2026-11-13 | Added readable hover/selected answers, click-to-submit feedback, adaptive long-question layout, and compact statistics controls | Stage Four: 37 passed; offscreen interaction and minimum-window checks passed | Not committed (user requested no commit/push) |
| 2026-11-14 | Limited hover and correctness colors to the relevant answer, made radio selection visible, and reserved feedback layout space | Stage Four: 37 passed; focused GUI behavior and stable-layout checks passed | Not committed |
| 2026-11-26 | Quality overhaul: dark theme, topic/difficulty/points chips, live timer, A-D/Enter shortcuts, richer feedback, five-tab statistics dashboard (KPIs, difficulty, timing, round trend, review), half-up percentage rounding; full unit tests with statement, branch, and MC/DC coverage and generated reports | Stage Four: 296 test executions passed; statement/branch/MC-DC 100%; reports in `test_reports/stage_four/` | Not committed |
