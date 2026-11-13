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

## Goal and scope

Create a PyQt6 quiz interface with final statistics and graphs, while extending
the shared question bank from its original 70 questions to at least 140 unique
questions. Carry forward Stage Three's multi-round timing, adaptive weights,
replay, and minimum-question rules.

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

- Each new game selects a balanced 24-question set from the bank: four per
  topic, with at least one question at each difficulty per topic and no
  duplicate question in a session. The active set follows Stage Three round
  and retirement rules.
- Present one question at a time with four selectable answers, a submit
  control, correctness feedback, and round progress.
- Measure response time from question display through answer submission.
- After each round, let the player continue or end the game. On exit, show a
  final summary and:
  - a topic chart comparing correct and incorrect answers;
  - a per-round chart comparing earned and maximum weighted points.
- Include text summaries and readable chart labels so results are not
  communicated by color alone.

## Proposed Stage Four structure

- `stage_four/question_loader.py`: load and validate the shared JSON data,
  including topic values and bank requirements.
- `stage_four/quiz_engine.py`: implement the session, round, timing, scoring,
  retirement, and adaptive-weight rules without Qt imports or terminal I/O.
- `stage_four/main_window.py`: PyQt6 question flow, progress, feedback, and
  replay/end-of-game navigation.
- `stage_four/statistics_widget.py`: graph widgets backed by testable summary
  data; use Qt painting to avoid adding a separate plotting dependency.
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
- [x] Port/adapt Stage Three rules for shuffled rounds, timing, replay,
  difficulty weights, and retirement without dropping below five questions.
- [x] Keep engine operations independent of widgets and test them with a fake
  clock and deterministic selection/shuffle functions.

### 3. Build the PyQt6 quiz interface

- [x] Add the start, question, feedback, progress, and round/replay views.
- [x] Prevent submitting without a selected answer and prevent duplicate
  submissions for one question.
- [x] Connect UI actions to the engine; keep scoring and adaptive behavior out
  of widget event handlers.
- [x] Handle question-file and startup errors visibly rather than starting
  with partial or default data.

### 4. Add final statistics and graphs

- [x] Aggregate answers by topic and scores by round from recorded engine
  results.
- [x] Display the text summary and the two proposed graphs at game end.
- [x] Test graph input data and labels independently; render widgets offscreen
  without brittle pixel-by-pixel assertions.

### 5. Verify, document, and deliver

- [x] Use a headless Qt platform for automated GUI tests and PyQt6's Qt test
  tools to exercise user interactions.
- [x] Test engine edge cases: invalid answers, slow or missed answers, average
  time equality, pool retirement boundaries, and replay.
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
- Stage Four launches a PyQt6 quiz with the balanced session and Stage Three
  round behavior.
- Final textual statistics and both graphs agree with recorded answers and
  weighted scores.
- GUI tests run offscreen; engine and bank tests are deterministic.
- Stage Four works on the supported Python/macOS environment, and Stage Two
  and Three still pass their tests.

## Execution log

| Date | Milestone | Test/verification result | Commit |
| --- | --- | --- | --- |
| 2026-11-13 | Bank categorized and expanded; six-topic, 24-question scope approved | 146 unique questions; topic minima met; answer-label counts 37/37/36/36 | In implementation commit |
| 2026-11-13 | Engine, PyQt6 UI, charts, scripts, tests, and README implemented | Stage Four: 37 passed; Stage One: 63 passed; Stage Two: 82 passed; Stage Three: 51 passed; Python 3.9.6 / PyQt6 6.7.1 | In implementation commit |
