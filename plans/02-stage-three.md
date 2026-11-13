# Stage 3 Implementation Plan

## Goal and scope

Build the multi-round quiz engine in `stage_three/`, continuing to read the
Stage 2 JSON question data and implementing the timing, retirement, and
adaptive-weight rules in `QUIZ_PROJECT.md`. Keep Stage 3 runnable and testable
on its own; avoid requiring the Stage 2 virtual environment or importing its
interactive entry point.

## Proposed design

- Keep question loading and schema validation consistent with Stage 2 and use
  the same repository-level `quiz_questions.json`; do not maintain a second
  copy of the question data.
- Separate pure round logic (order/pool updates, timing analysis, weights,
  scoring) from terminal interaction.
- Record each answered question's identity, correctness, elapsed seconds, and
  round weight in explicit round-result data.
- Inject a monotonic clock and shuffle dependency so timing and ordering can
  be tested deterministically.
- Preserve the Stage 2 weighted score display and add a replay prompt after
  every round.

## Work sequence (TDD)

1. **Load Stage 2 data:** test Stage 3's loader/startup against the shared JSON
   file and verify it rejects the same malformed data as Stage 2. Avoid
   working-directory-dependent file paths.
2. **Prepare each round:** test that all currently available questions appear
   once per round and that the order is shuffled through a controllable
   dependency. Do not assert an unpredictable order from the global RNG.
3. **Record responses and time:** control the clock in tests; measure from
   display of the question and choices until submission. Record elapsed
   seconds and correctness for correct, incorrect, blank, and invalid answers.
4. **Analyze round timing:** test that the average includes every answered
   question, including incorrect and invalid answers. A question is eligible
   for retirement only when it was correct and strictly faster than the
   average; equality is not eligible.
5. **Update the question pool:** test no eligible questions, removing eligible
   questions when at least five will remain, and the boundary where removing
   all eligible questions would leave fewer than five. In that case, retain
   enough eligible questions to keep at least five; use a documented,
   deterministic selection order.
6. **Calculate next-round weights:** test that only the immediately previous
   result is used. Increase base difficulty weight by one if the answer was
   missed or took at least 10 seconds; if both apply, increase it only once.
   Otherwise retain the base weight.
7. **Replay and round scoring:** test replay accepted/declined, updated pool and
   weights for the next round, correct count, earned points, and maximum
   points for each round.
8. **Integration and regression:** run a full multi-round test with injected
   answers, clock, and shuffle; then run the Stage 3 suite and a terminal smoke
   test.

## Test boundaries

- Use a fake clock with predetermined timestamps; never sleep in tests.
- Use a deterministic shuffle stub and assert membership/uniqueness separately
  from the chosen order.
- Cover average-time values on both sides of a candidate answer, including
  exact equality.
- Exercise pool sizes where retirement would leave exactly five and where it
  would leave fewer than five.
- Cover answers at just below, exactly at, and above 10 seconds, as well as a
  slow incorrect answer.
- Verify retired questions never return and weights do not accumulate across
  rounds beyond the previous-round rule.

## Definition of done

- Every round uses the current question pool once, in shuffled order.
- Per-question timing and correctness are retained for round analysis.
- Retirement never leaves fewer than five questions and follows the strict
  faster-than-average condition.
- Next-round weights follow the previous-round miss/10-second rule exactly.
- Each round reports its correct count and earned/maximum weighted score.
- The replay flow, Stage 3 tests, and terminal launch work using the shared
  Stage 2 question data and Python 3.9.
