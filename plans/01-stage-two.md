# Stage 2 Implementation Plan

## Goal and scope

Implement the file-backed, difficulty-weighted quiz described in
`QUIZ_PROJECT.md`. Keep Stage 2 self-contained under `stage_two/`; it should
not import Stage 1 implementation details. Use JSON, matching the existing
repository-level `quiz_questions.json` format, after validating that the full
file meets Stage 2 requirements.

## Proposed structure

- `stage_two/question_loader.py`: read JSON and validate the quiz data.
- `stage_two/quiz.py`: answer handling, weighted scoring, and game flow.
- `stage_two/main.py` (or a small entry point in `quiz.py`): load the default
  question file and start the game.
- `stage_two/tests/test_question_loader.py`: loader and schema tests.
- `stage_two/tests/test_quiz.py`: answer, scoring, and game-flow tests.
- Keep the existing setup and run scripts; update them only if implementation
  or test dependencies require it.

## Work sequence (TDD)

1. **Audit the data and runtime:** verify the existing JSON's question count,
   difficulty values, and exact A-D option schema. Define the resolved default
   data-file path so launch behavior does not depend on the caller's current
   directory.
2. **Load valid questions:** write a temporary-file test for a valid quiz with
   at least five questions; implement JSON loading and return a typed,
   predictable question collection.
3. **Reject invalid input data:** add tests for an unreadable/missing file,
   invalid JSON, wrong root structure, fewer than five questions, missing or
   blank text, missing fields, wrong option labels/count, invalid correct
   label, and unsupported difficulty. Implement clear, contextual errors;
   never skip bad entries or substitute defaults.
4. **Answer and weight rules:** test case/whitespace normalization, invalid
   answers, the easy/medium/hard weights (1/2/3), and incorrect answers earning
   zero. Implement these as small independently testable functions.
5. **Weighted totals:** test earned and maximum points and percentage
   rounding, including all-correct and all-incorrect cases. Derive maximum
   points from the loaded questions, not a fixed constant.
6. **File-backed game flow:** inject answers and capture output to verify each
   loaded question and its options are presented once, feedback reveals the
   correct option, and the final correct count and weighted result are shown.
7. **Verify and document:** run the complete Stage 2 test suite and a terminal
   smoke test from both the stage directory and another working directory.

## Test fixtures and isolation

- Build loader fixtures with `tmp_path`; do not mutate the shared
  `quiz_questions.json`.
- Cover each validation rule independently so failures identify the malformed
  field or question.
- Inject input/output functions for interaction tests; no tests should wait
  for real input.
- Test file-not-found and parse/validation failures by their explicit error
  types/messages without broad exception assertions.

## Definition of done

- The game loads the repository question file at startup and validates every
  question before play.
- It enforces all Stage 2 data, answer, and difficulty requirements.
- Correct count, earned/maximum weighted points, and rounded percentage are
  correct and displayed.
- Loader, scoring, and game-flow tests pass under the Stage 2 test runner on
  Python 3.9.
- Invalid data fails clearly; no malformed question is silently ignored.
