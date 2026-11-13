# Stage Four Implementation Plan

## Status

**Planning complete; implementation not started.** Use the checklists and
execution log below to record completed work, test results, and commits.

## Goal and scope

Create a PyQt6 quiz interface with final statistics and graphs, while extending
the shared question bank from its current 70 questions to at least 140 unique
questions. Carry forward Stage Three's multi-round timing, adaptive weights,
replay, and minimum-question rules unless implementation uncovers a necessary
change that is agreed before coding.

## Proposed question-bank targets

- Add a `topic` field to every question in the shared
  `quiz_questions.json`; keep the existing question, options,
  `correct_answer`, and difficulty fields.
- Use these topic values: `testing`, `versioning_release`, `git_github`,
  `c_programming`, and `software_architecture`.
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

- Each new game selects a balanced 20-question set from the bank: four per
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

- [ ] Audit current questions, tag each with a topic, and measure topic and
  difficulty counts.
- [ ] Write questions to fill topic/difficulty gaps and reach at least 140
  total.
- [ ] Add bank-level tests for schema, question uniqueness, total count, topic
  minimums, difficulty coverage, and answer-label balance.
- [ ] Review all new questions for factual correctness and one unambiguous
  correct answer.

### 2. Implement the Stage Four engine

- [ ] Define data records for questions, answers, elapsed time, round score,
  and topic.
- [ ] Add a topic-balanced 20-question selector with injectable randomness.
- [ ] Port/adapt Stage Three rules for shuffled rounds, timing, replay,
  difficulty weights, and retirement without dropping below five questions.
- [ ] Keep engine operations independent of widgets and test them with a fake
  clock and deterministic selection/shuffle functions.

### 3. Build the PyQt6 quiz interface

- [ ] Add the start, question, feedback, progress, and round/replay views.
- [ ] Prevent submitting without a selected answer and prevent duplicate
  submissions for one question.
- [ ] Connect UI actions to the engine; keep scoring and adaptive behavior out
  of widget event handlers.
- [ ] Handle question-file and startup errors visibly rather than starting
  with partial or default data.

### 4. Add final statistics and graphs

- [ ] Aggregate answers by topic and scores by round from recorded engine
  results.
- [ ] Display the text summary and the two proposed graphs at game end.
- [ ] Test graph input data and labels independently; render widgets offscreen
  without brittle pixel-by-pixel assertions.

### 5. Verify, document, and deliver

- [ ] Use a headless Qt platform for automated GUI tests and PyQt6's Qt test
  tools to exercise user interactions.
- [ ] Test engine edge cases: invalid answers, slow or missed answers, average
  time equality, pool retirement boundaries, and replay.
- [ ] Run the complete Stage Four suite and smoke-test launch from the stage
  directory and an unrelated working directory.
- [ ] Run Stage Two and Stage Three regression suites against the expanded
  shared question bank.
- [ ] Document setup, launch, question selection, and final statistics in a
  Stage Four README.
- [ ] Record the implementation commit(s), test results, and any deviations
  from this plan in the execution log.

## Definition of done

- The question bank contains at least 140 unique, validated questions and
  meets every topic and difficulty minimum.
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
| 2026-11-13 | Plan created; implementation not started | Pending | Pending |
