# Test group: test_round_engine

Source: `stage_three/tests/test_round_engine.py`  
Run: 2026-11-26 23:57:41 CET (revision 660d09b (working tree has uncommitted changes))

Round engine: question pool, shuffling, adaptive weights, results, retirement.

Unit under test: the pure functions of ``round_engine``. These tests carry the Stage Three rules: the five-question minimum, the 10-second slow threshold, "strictly faster than the average" eligibility, one-point weight increases, and retirement of eligible questions in pool order. Every compound decision has MC/DC pairs, and every numeric limit is tested below, on, and above the limit.

**Status: FAIL** - 0 of 94 executions passed across 22 test cases. Not successful: test_pool_needs_at_least_five_questions, test_base_weights_follow_the_brief, test_unsupported_difficulty_is_rejected, test_prepare_round_returns_the_shuffled_copy_and_keeps_the_pool, test_prepare_round_calls_the_shuffle_function_once_with_a_list, test_prepare_round_enforces_the_five_question_minimum, test_first_round_weight_is_the_base_weight, test_record_of_another_question_does_not_change_the_weight, test_adaptive_weight_adds_at_most_one_point, test_round_result_summarises_times_counts_and_points, test_round_result_of_a_single_answer_is_valid, test_round_result_of_all_wrong_answers_earns_zero, test_percentage_rounds_halves_up, test_round_result_rejects_an_empty_round, test_round_result_rejects_invalid_elapsed_times, test_round_result_rejects_non_positive_weights, test_only_correct_answers_strictly_faster_than_average_are_eligible, test_equal_to_average_is_not_faster_than_average, test_retirement_never_leaves_fewer_than_five_questions, test_retirement_follows_pool_order_not_answer_order, test_retirement_ignores_answers_for_questions_not_in_the_pool, test_update_pool_rejects_pools_below_the_minimum.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 94 | 0 | 0 | 94 |

`....................` 0/94 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_pool_needs_at_least_five_questions](#test_pool_needs_at_least_five_questions) | BOUNDARY, BRANCH | 6 | FAIL |
| [test_base_weights_follow_the_brief](#test_base_weights_follow_the_brief) | STATEMENT, BRANCH, EQUIVALENCE, MCDC | 3 | FAIL |
| [test_unsupported_difficulty_is_rejected](#test_unsupported_difficulty_is_rejected) | MCDC, BRANCH, EQUIVALENCE | 6 | FAIL |
| [test_prepare_round_returns_the_shuffled_copy_and_keeps_the_pool](#test_prepare_round_returns_the_shuffled_copy_and_keeps_the_pool) | STATEMENT, BRANCH | 1 | FAIL |
| [test_prepare_round_calls_the_shuffle_function_once_with_a_list](#test_prepare_round_calls_the_shuffle_function_once_with_a_list) | STATEMENT | 1 | FAIL |
| [test_prepare_round_enforces_the_five_question_minimum](#test_prepare_round_enforces_the_five_question_minimum) | BOUNDARY, BRANCH | 4 | FAIL |
| [test_first_round_weight_is_the_base_weight](#test_first_round_weight_is_the_base_weight) | BRANCH, MCDC | 3 | FAIL |
| [test_record_of_another_question_does_not_change_the_weight](#test_record_of_another_question_does_not_change_the_weight) | MCDC, BRANCH | 1 | FAIL |
| [test_adaptive_weight_adds_at_most_one_point](#test_adaptive_weight_adds_at_most_one_point) | MCDC, BOUNDARY, BRANCH | 33 | FAIL |
| [test_round_result_summarises_times_counts_and_points](#test_round_result_summarises_times_counts_and_points) | STATEMENT, BRANCH | 1 | FAIL |
| [test_round_result_of_a_single_answer_is_valid](#test_round_result_of_a_single_answer_is_valid) | BOUNDARY | 1 | FAIL |
| [test_round_result_of_all_wrong_answers_earns_zero](#test_round_result_of_all_wrong_answers_earns_zero) | BOUNDARY, EQUIVALENCE | 1 | FAIL |
| [test_percentage_rounds_halves_up](#test_percentage_rounds_halves_up) | BOUNDARY, EQUIVALENCE | 7 | FAIL |
| [test_round_result_rejects_an_empty_round](#test_round_result_rejects_an_empty_round) | BOUNDARY, BRANCH | 1 | FAIL |
| [test_round_result_rejects_invalid_elapsed_times](#test_round_result_rejects_invalid_elapsed_times) | MCDC, BOUNDARY, BRANCH | 5 | FAIL |
| [test_round_result_rejects_non_positive_weights](#test_round_result_rejects_non_positive_weights) | BOUNDARY, BRANCH | 2 | FAIL |
| [test_only_correct_answers_strictly_faster_than_average_are_eligible](#test_only_correct_answers_strictly_faster_than_average_are_eligible) | MCDC, BRANCH | 1 | FAIL |
| [test_equal_to_average_is_not_faster_than_average](#test_equal_to_average_is_not_faster_than_average) | BOUNDARY, BRANCH | 6 | FAIL |
| [test_retirement_never_leaves_fewer_than_five_questions](#test_retirement_never_leaves_fewer_than_five_questions) | MCDC, BOUNDARY, BRANCH | 7 | FAIL |
| [test_retirement_follows_pool_order_not_answer_order](#test_retirement_follows_pool_order_not_answer_order) | BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_retirement_ignores_answers_for_questions_not_in_the_pool](#test_retirement_ignores_answers_for_questions_not_in_the_pool) | BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_update_pool_rejects_pools_below_the_minimum](#test_update_pool_rejects_pools_below_the_minimum) | BOUNDARY, BRANCH | 2 | FAIL |

## test_pool_needs_at_least_five_questions

**A game pool is created only from five or more questions.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Pools of 0, 1, 4, 5, 6, and 146 questions.

Why this test exists and what it covers:

- Boundary values around MINIMUM_QUESTION_COUNT (5): 4 fails, 5 passes.

Expected result:

Fewer than five raise ValueError; otherwise one QuestionItem per question with stable ids 0..n-1 in input order.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0-False | FAIL | 0.8 ms |
| 1-False | FAIL | 0.8 ms |
| 4-False | FAIL | 0.8 ms |
| 5-True | FAIL | 0.8 ms |
| 6-True | FAIL | 0.7 ms |
| 146-True | FAIL | 1.0 ms |

</details>

Failure `0-False`:

```text
tests/test_round_engine.py:68: in test_pool_needs_at_least_five_questions
    create_question_pool(questions)
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `1-False`:

```text
tests/test_round_engine.py:68: in test_pool_needs_at_least_five_questions
    create_question_pool(questions)
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `4-False`:

```text
tests/test_round_engine.py:68: in test_pool_needs_at_least_five_questions
    create_question_pool(questions)
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `5-True`:

```text
tests/test_round_engine.py:70: in test_pool_needs_at_least_five_questions
    pool = create_question_pool(questions)
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `6-True`:

```text
tests/test_round_engine.py:70: in test_pool_needs_at_least_five_questions
    pool = create_question_pool(questions)
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `146-True`:

```text
tests/test_round_engine.py:70: in test_pool_needs_at_least_five_questions
    pool = create_question_pool(questions)
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_base_weights_follow_the_brief

**Base difficulty weights are 1, 2, and 3.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
- Coverage type: STATEMENT, BRANCH, EQUIVALENCE, MCDC

Test situation:

Each supported difficulty.

Why this test exists and what it covers:

- Valid values are the all-False vector of the decision 'not isinstance(d, str) or d not in WEIGHTS' that anchors its pairs.

Expected result:

easy 1, medium 2, hard 3.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| easy-1 | FAIL | 0.8 ms |
| medium-2 | FAIL | 0.9 ms |
| hard-3 | FAIL | 0.9 ms |

</details>

Failure `easy-1`:

```text
tests/test_round_engine.py:86: in test_base_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `medium-2`:

```text
tests/test_round_engine.py:86: in test_base_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `hard-3`:

```text
tests/test_round_engine.py:86: in test_base_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

## test_unsupported_difficulty_is_rejected

**Unknown or wrongly typed difficulty raises ValueError.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
- Coverage type: MCDC, BRANCH, EQUIVALENCE

Test situation:

Null, number, unhashable list, unknown/capitalised/empty text.

Why this test exists and what it covers:

- MC/DC for 'not isinstance(d, str) or d not in WEIGHTS': type-* make condition 1 True; value-* keep it False and make condition 2 True.

Expected result:

ValueError 'Unsupported difficulty' (never a TypeError).

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | FAIL | 0.9 ms |
| type-int | FAIL | 0.7 ms |
| type-unhashable-list | FAIL | 0.7 ms |
| value-unknown | FAIL | 1.0 ms |
| value-capitalised | FAIL | 0.7 ms |
| value-empty | FAIL | 0.7 ms |

</details>

Failure `type-null`:

```text
tests/test_round_engine.py:111: in test_unsupported_difficulty_is_rejected
    difficulty_weight(difficulty)
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `type-int`:

```text
tests/test_round_engine.py:111: in test_unsupported_difficulty_is_rejected
    difficulty_weight(difficulty)
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `type-unhashable-list`:

```text
tests/test_round_engine.py:111: in test_unsupported_difficulty_is_rejected
    difficulty_weight(difficulty)
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-unknown`:

```text
tests/test_round_engine.py:111: in test_unsupported_difficulty_is_rejected
    difficulty_weight(difficulty)
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-capitalised`:

```text
tests/test_round_engine.py:111: in test_unsupported_difficulty_is_rejected
    difficulty_weight(difficulty)
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-empty`:

```text
tests/test_round_engine.py:111: in test_unsupported_difficulty_is_rejected
    difficulty_weight(difficulty)
round_engine.py:47: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

## test_prepare_round_returns_the_shuffled_copy_and_keeps_the_pool

**Each round is a shuffled copy; the stored pool keeps its order.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

A six-question pool and a shuffle function that reverses the list in place.

Why this test exists and what it covers:

- The shuffle function is injected so the order is deterministic; the pool tuple must not be mutated (retirement relies on pool order).

Expected result:

The round is the reversed pool; the pool is unchanged; every question appears exactly once.

Failure ``:

```text
tests/test_round_engine.py:129: in test_prepare_round_returns_the_shuffled_copy_and_keeps_the_pool
    pool = make_pool(6)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_prepare_round_calls_the_shuffle_function_once_with_a_list

**The shuffle function receives a fresh list exactly once.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT

Test situation:

A recording shuffle function is injected.

Why this test exists and what it covers:

- Proves the engine shuffles at the start of every round (one call per round) and does not hand the pool itself to the shuffler.

Expected result:

One call with a list equal to the pool contents.

Failure ``:

```text
tests/test_round_engine.py:148: in test_prepare_round_calls_the_shuffle_function_once_with_a_list
    pool = make_pool(5)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_prepare_round_enforces_the_five_question_minimum

**A round never starts with fewer than five questions.**

- Result: **FAIL** (0 passed, 4 failed, 0 errors, 0 skipped of 4)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Pools of 0, 4, 5, and 6 items (QuestionItem tuples built directly so the pool factory's own check is bypassed).

Why this test exists and what it covers:

- Boundary: 4 fails, 5 passes.

Expected result:

ValueError 'at least 5 questions' below the minimum.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0-False | FAIL | 0.8 ms |
| 4-False | FAIL | 0.9 ms |
| 5-True | FAIL | 0.8 ms |
| 6-True | FAIL | 1.1 ms |

</details>

Failure `0-False`:

```text
tests/test_round_engine.py:173: in test_prepare_round_enforces_the_five_question_minimum
    prepare_round(pool, lambda _items: None)
round_engine.py:60: in prepare_round
    raise NotImplementedError("prepare_round is not implemented yet.")
E   NotImplementedError: prepare_round is not implemented yet.
```

Failure `4-False`:

```text
tests/test_round_engine.py:173: in test_prepare_round_enforces_the_five_question_minimum
    prepare_round(pool, lambda _items: None)
round_engine.py:60: in prepare_round
    raise NotImplementedError("prepare_round is not implemented yet.")
E   NotImplementedError: prepare_round is not implemented yet.
```

Failure `5-True`:

```text
tests/test_round_engine.py:170: in test_prepare_round_enforces_the_five_question_minimum
    assert len(prepare_round(pool, lambda _items: None)) == count
round_engine.py:60: in prepare_round
    raise NotImplementedError("prepare_round is not implemented yet.")
E   NotImplementedError: prepare_round is not implemented yet.
```

Failure `6-True`:

```text
tests/test_round_engine.py:170: in test_prepare_round_enforces_the_five_question_minimum
    assert len(prepare_round(pool, lambda _items: None)) == count
round_engine.py:60: in prepare_round
    raise NotImplementedError("prepare_round is not implemented yet.")
E   NotImplementedError: prepare_round is not implemented yet.
```

## test_first_round_weight_is_the_base_weight

**Without a previous result the weight equals the difficulty weight.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
- Coverage type: BRANCH, MCDC

Test situation:

No previous record (first round).

Why this test exists and what it covers:

- Decision 'previous is None or previous.id != question.id': condition 1 True (short-circuit). Pair for condition 1: this test (T -> base) versus a matching record (F, F -> continue to the adaptive rules).

Expected result:

The unchanged base weight.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| easy | FAIL | 0.7 ms |
| medium | FAIL | 0.7 ms |
| hard | FAIL | 0.8 ms |

</details>

Failure `easy`:

```text
tests/test_round_engine.py:193: in test_first_round_weight_is_the_base_weight
    assert weight_for_question(item) == difficulty_weight(difficulty)
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium`:

```text
tests/test_round_engine.py:193: in test_first_round_weight_is_the_base_weight
    assert weight_for_question(item) == difficulty_weight(difficulty)
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard`:

```text
tests/test_round_engine.py:193: in test_first_round_weight_is_the_base_weight
    assert weight_for_question(item) == difficulty_weight(difficulty)
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

## test_record_of_another_question_does_not_change_the_weight

**A previous record for a different question id is ignored.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH

Test situation:

The previous record belongs to question 7, not question 0, and describes a miss that would otherwise add a point.

Why this test exists and what it covers:

- Decision 'previous is None or previous.id != question.id': condition 1 False, condition 2 True. Pair for condition 2: a matching id (F, F).

Expected result:

The base weight (no increase).

Failure ``:

```text
tests/test_round_engine.py:211: in test_record_of_another_question_does_not_change_the_weight
    assert weight_for_question(item, record(other, correct=False, elapsed=99.0)) == 2
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

## test_adaptive_weight_adds_at_most_one_point

**A previous miss or a 10 s+ answer adds exactly one point.**

- Result: **FAIL** (0 passed, 33 failed, 0 errors, 0 skipped of 33)
- Coverage type: MCDC, BOUNDARY, BRANCH

Test situation:

Every difficulty combined with correct/missed answers at 0 s, just below 10 s, exactly 10 s, just above 10 s, and very slow.

Why this test exists and what it covers:

- Decision 'not previous.correct or previous.elapsed >= 10': a miss makes condition 1 True (short-circuit); a correct answer keeps it False so condition 2 decides - the correct-fast / correct-slow cases are its pair and the miss / correct-fast cases are the pair for condition 1.
- Boundary: 9.999 s (no increase) versus 10.0 s (increase). A missed and slow answer still increases by only one.

Expected result:

base weight + increase.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| easy-1-correct-instant | FAIL | 1.1 ms |
| easy-1-correct-fast | FAIL | 1.2 ms |
| easy-1-correct-just-below-10s | FAIL | 1.6 ms |
| easy-1-correct-exactly-10s | FAIL | 1.3 ms |
| easy-1-correct-just-above-10s | FAIL | 1.3 ms |
| easy-1-correct-very-slow | FAIL | 1.3 ms |
| easy-1-missed-instant | FAIL | 2.0 ms |
| easy-1-missed-fast | FAIL | 1.2 ms |
| easy-1-missed-just-below-10s | FAIL | 1.2 ms |
| easy-1-missed-and-exactly-slow | FAIL | 1.4 ms |
| easy-1-missed-and-very-slow | FAIL | 2.2 ms |
| medium-2-correct-instant | FAIL | 1.3 ms |
| medium-2-correct-fast | FAIL | 1.5 ms |
| medium-2-correct-just-below-10s | FAIL | 1.2 ms |
| medium-2-correct-exactly-10s | FAIL | 1.0 ms |
| medium-2-correct-just-above-10s | FAIL | 1.1 ms |
| medium-2-correct-very-slow | FAIL | 2.8 ms |
| medium-2-missed-instant | FAIL | 2.1 ms |
| medium-2-missed-fast | FAIL | 2.1 ms |
| medium-2-missed-just-below-10s | FAIL | 1.3 ms |
| medium-2-missed-and-exactly-slow | FAIL | 1.5 ms |
| medium-2-missed-and-very-slow | FAIL | 1.4 ms |
| hard-3-correct-instant | FAIL | 1.3 ms |
| hard-3-correct-fast | FAIL | 1.8 ms |
| hard-3-correct-just-below-10s | FAIL | 1.1 ms |
| hard-3-correct-exactly-10s | FAIL | 1.2 ms |
| hard-3-correct-just-above-10s | FAIL | 1.3 ms |
| hard-3-correct-very-slow | FAIL | 1.0 ms |
| hard-3-missed-instant | FAIL | 1.1 ms |
| hard-3-missed-fast | FAIL | 1.0 ms |
| hard-3-missed-just-below-10s | FAIL | 1.0 ms |
| hard-3-missed-and-exactly-slow | FAIL | 1.1 ms |
| hard-3-missed-and-very-slow | FAIL | 1.0 ms |

</details>

Failure `easy-1-correct-instant`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-correct-fast`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-correct-just-below-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-correct-exactly-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-correct-just-above-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-correct-very-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-instant`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-fast`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-just-below-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-and-exactly-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-and-very-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-instant`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-fast`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-just-below-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-exactly-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-just-above-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-very-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-instant`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-fast`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-just-below-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-and-exactly-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-and-very-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-instant`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-fast`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-just-below-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-exactly-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-just-above-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-very-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-instant`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-fast`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-just-below-10s`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-and-exactly-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-and-very-slow`:

```text
tests/test_round_engine.py:249: in test_adaptive_weight_adds_at_most_one_point
    assert weight_for_question(item, previous) == base + increase
round_engine.py:68: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

## test_round_result_summarises_times_counts_and_points

**A round result aggregates all answers, correct or not.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

Three answers (1 s correct w1, 3 s wrong w2, 8 s correct w3).

Why this test exists and what it covers:

- The average includes the incorrect answer; earned points count only correct answers' weights; the maximum counts every question.

Expected result:

average 4.0 s, 2 correct, 4 earned, 6 maximum, 67 percent.

Failure ``:

```text
tests/test_round_engine.py:265: in test_round_result_summarises_times_counts_and_points
    pool = make_pool(5)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_round_result_of_a_single_answer_is_valid

**One answer is the smallest valid round.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY

Test situation:

A single correct answer taking 0 s (also the lowest legal time).

Why this test exists and what it covers:

- Boundaries: one record; elapsed time exactly 0 is accepted.

Expected result:

average 0.0, 1 of 1 correct, 100 percent.

Failure ``:

```text
tests/test_round_engine.py:289: in test_round_result_of_a_single_answer_is_valid
    result = calculate_round_result((record(make_pool(5)[0], True, 0.0, 2),))
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_round_result_of_all_wrong_answers_earns_zero

**All-wrong rounds earn zero points.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

Five incorrect answers.

Why this test exists and what it covers:

- Lower boundary of the score; the average time is still computed.

Expected result:

0 correct, 0 earned, 5 maximum, 0 percent.

Failure ``:

```text
tests/test_round_engine.py:305: in test_round_result_of_all_wrong_answers_earns_zero
    pool = make_pool(5)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_percentage_rounds_halves_up

**Percentages are rounded to the nearest whole number, halves up.**

- Result: **FAIL** (0 passed, 7 failed, 0 errors, 0 skipped of 7)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

Weight-1 rounds of 3 or 8 questions that give exact .5 fractions (12.5, 37.5, 62.5, 87.5), thirds, and a perfect score.

Why this test exists and what it covers:

- Python's round() would give 12 for 12.5 (banker's rounding); the brief asks for the nearest whole number, so a half goes up.

Expected result:

The documented percentage.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 12.5-rounds-up | FAIL | 0.9 ms |
| 37.5-rounds-up | FAIL | 1.0 ms |
| 62.5-rounds-up | FAIL | 0.8 ms |
| 87.5-rounds-up | FAIL | 0.8 ms |
| 33.3-rounds-down | FAIL | 0.8 ms |
| 66.7-rounds-up | FAIL | 0.8 ms |
| full | FAIL | 1.1 ms |

</details>

Failure `12.5-rounds-up`:

```text
tests/test_round_engine.py:337: in test_percentage_rounds_halves_up
    result = calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `37.5-rounds-up`:

```text
tests/test_round_engine.py:337: in test_percentage_rounds_halves_up
    result = calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `62.5-rounds-up`:

```text
tests/test_round_engine.py:337: in test_percentage_rounds_halves_up
    result = calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `87.5-rounds-up`:

```text
tests/test_round_engine.py:337: in test_percentage_rounds_halves_up
    result = calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `33.3-rounds-down`:

```text
tests/test_round_engine.py:337: in test_percentage_rounds_halves_up
    result = calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `66.7-rounds-up`:

```text
tests/test_round_engine.py:337: in test_percentage_rounds_halves_up
    result = calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `full`:

```text
tests/test_round_engine.py:337: in test_percentage_rounds_halves_up
    result = calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_round_result_rejects_an_empty_round

**A round needs at least one answer.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

An empty record list (lower boundary).

Why this test exists and what it covers:

- True branch of 'not records'.

Expected result:

ValueError 'at least one answer'.

Failure ``:

```text
tests/test_round_engine.py:354: in test_round_result_rejects_an_empty_round
    calculate_round_result(())
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_round_result_rejects_invalid_elapsed_times

**Non-finite or negative response times are rejected.**

- Result: **FAIL** (0 passed, 5 failed, 0 errors, 0 skipped of 5)
- Coverage type: MCDC, BOUNDARY, BRANCH

Test situation:

NaN, +/-infinity, -0.001 (just below the 0 boundary), -1.

Why this test exists and what it covers:

- Decision 'not isfinite(t) or t < 0': nan/inf make condition 1 True; negative finite values keep it False and make condition 2 True; valid values (other tests) are the all-False vector.
- Boundary: -0.001 fails while exactly 0.0 passes (single-answer test).

Expected result:

ValueError 'finite and non-negative'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-nan | FAIL | 0.9 ms |
| type-inf | FAIL | 0.8 ms |
| type-minus-inf | FAIL | 0.9 ms |
| value-just-below-zero | FAIL | 1.0 ms |
| value-negative | FAIL | 0.7 ms |

</details>

Failure `type-nan`:

```text
tests/test_round_engine.py:380: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((record(make_pool(5)[0], True, elapsed, 1),))
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `type-inf`:

```text
tests/test_round_engine.py:380: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((record(make_pool(5)[0], True, elapsed, 1),))
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `type-minus-inf`:

```text
tests/test_round_engine.py:380: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((record(make_pool(5)[0], True, elapsed, 1),))
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `value-just-below-zero`:

```text
tests/test_round_engine.py:380: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((record(make_pool(5)[0], True, elapsed, 1),))
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `value-negative`:

```text
tests/test_round_engine.py:380: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((record(make_pool(5)[0], True, elapsed, 1),))
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_round_result_rejects_non_positive_weights

**Question weights must be positive.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Weight 0 (boundary) and -1.

Why this test exists and what it covers:

- True branch of 'weight <= 0'; weight 1 is the first accepted value.

Expected result:

ValueError 'weight must be positive'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0 | FAIL | 0.9 ms |
| -1 | FAIL | 0.7 ms |

</details>

Failure `0`:

```text
tests/test_round_engine.py:394: in test_round_result_rejects_non_positive_weights
    calculate_round_result((record(make_pool(5)[0], True, 1.0, weight),))
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `-1`:

```text
tests/test_round_engine.py:394: in test_round_result_rejects_non_positive_weights
    calculate_round_result((record(make_pool(5)[0], True, 1.0, weight),))
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_only_correct_answers_strictly_faster_than_average_are_eligible

**Eligible = correct AND strictly faster than the round average.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH

Test situation:

Times 1, 2, 3, 10 (average 4): a fast correct, a fast wrong, a fast correct, and a slow correct answer.

Why this test exists and what it covers:

- Decision 'record.correct and record.elapsed < average': (T,T)->T for ids 0 and 2; (T,F)->F for id 3 (pair for condition 2); (F,-)->F for id 1, a fast but wrong answer (pair for condition 1).

Expected result:

{0, 2}.

Failure ``:

```text
tests/test_round_engine.py:420: in test_only_correct_answers_strictly_faster_than_average_are_eligible
    result = make_result((True, 1.0), (False, 2.0), (True, 3.0), (True, 10.0))
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_equal_to_average_is_not_faster_than_average

**The average boundary is strict: equal is not 'faster'.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Answers exactly at, just below, and just above the average, all wrong answers, and a single answer (always equal to its own average).

Why this test exists and what it covers:

- Boundary of 'elapsed < average': below (eligible), on (not), above (not).

Expected result:

Only strictly-faster correct answers are eligible.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| all-equal-to-average | FAIL | 0.8 ms |
| one-below-one-above | FAIL | 0.7 ms |
| just-below-and-above-average | FAIL | 0.8 ms |
| equal-to-average-excluded | FAIL | 0.8 ms |
| all-wrong | FAIL | 0.8 ms |
| single-answer-equals-average | FAIL | 0.9 ms |

</details>

Failure `all-equal-to-average`:

```text
tests/test_round_engine.py:446: in test_equal_to_average_is_not_faster_than_average
    assert eligible_question_ids(make_result(*specs)) == expected
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `one-below-one-above`:

```text
tests/test_round_engine.py:446: in test_equal_to_average_is_not_faster_than_average
    assert eligible_question_ids(make_result(*specs)) == expected
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `just-below-and-above-average`:

```text
tests/test_round_engine.py:446: in test_equal_to_average_is_not_faster_than_average
    assert eligible_question_ids(make_result(*specs)) == expected
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `equal-to-average-excluded`:

```text
tests/test_round_engine.py:446: in test_equal_to_average_is_not_faster_than_average
    assert eligible_question_ids(make_result(*specs)) == expected
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `all-wrong`:

```text
tests/test_round_engine.py:446: in test_equal_to_average_is_not_faster_than_average
    assert eligible_question_ids(make_result(*specs)) == expected
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `single-answer-equals-average`:

```text
tests/test_round_engine.py:446: in test_equal_to_average_is_not_faster_than_average
    assert eligible_question_ids(make_result(*specs)) == expected
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_retirement_never_leaves_fewer_than_five_questions

**Eligible questions are retired only while five or more remain.**

- Result: **FAIL** (0 passed, 7 failed, 0 errors, 0 skipped of 7)
- Coverage type: MCDC, BOUNDARY, BRANCH

Test situation:

Pools of 5-10 questions where 0 to 9 questions are eligible, including leaving exactly five and fewer than five possible.

Why this test exists and what it covers:

- Decision 'id in eligible and remaining > 5': (T,T)->retire; (T,F)->keep (eligible but the pool is at the minimum: pair for condition 2); (F,-)->keep (not eligible: pair for condition 1).
- Boundary: exactly five remaining (no further retirement) versus six (one more may go). Retirement follows pool order, earliest first.

Expected result:

The documented remaining ids, in pool order, never below five.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| pool-5-minimum-keeps-all | FAIL | 0.9 ms |
| pool-6-one-eligible-leaves-5 | FAIL | 0.8 ms |
| pool-6-two-eligible-retires-only-first | FAIL | 0.9 ms |
| pool-7-three-eligible-retires-two | FAIL | 0.8 ms |
| pool-8-three-eligible-leaves-5 | FAIL | 0.9 ms |
| pool-10-many-eligible | FAIL | 1.7 ms |
| no-eligible-keeps-all | FAIL | 23.2 ms |

</details>

Failure `pool-5-minimum-keeps-all`:

```text
tests/test_round_engine.py:487: in test_retirement_never_leaves_fewer_than_five_questions
    pool = make_pool(pool_size)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `pool-6-one-eligible-leaves-5`:

```text
tests/test_round_engine.py:487: in test_retirement_never_leaves_fewer_than_five_questions
    pool = make_pool(pool_size)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `pool-6-two-eligible-retires-only-first`:

```text
tests/test_round_engine.py:487: in test_retirement_never_leaves_fewer_than_five_questions
    pool = make_pool(pool_size)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `pool-7-three-eligible-retires-two`:

```text
tests/test_round_engine.py:487: in test_retirement_never_leaves_fewer_than_five_questions
    pool = make_pool(pool_size)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `pool-8-three-eligible-leaves-5`:

```text
tests/test_round_engine.py:487: in test_retirement_never_leaves_fewer_than_five_questions
    pool = make_pool(pool_size)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `pool-10-many-eligible`:

```text
tests/test_round_engine.py:487: in test_retirement_never_leaves_fewer_than_five_questions
    pool = make_pool(pool_size)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `no-eligible-keeps-all`:

```text
tests/test_round_engine.py:487: in test_retirement_never_leaves_fewer_than_five_questions
    pool = make_pool(pool_size)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_retirement_follows_pool_order_not_answer_order

**Which eligible question is retired is deterministic.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

Six questions, ids 1 and 4 eligible, answered in reverse order (the round was shuffled).

Why this test exists and what it covers:

- Only one question may leave (six -> five); the earliest eligible one in pool order (id 1) must be chosen even though id 4 was answered first.

Expected result:

Question 1 retired, 0 2 3 4 5 remain.

Failure ``:

```text
tests/test_round_engine.py:508: in test_retirement_follows_pool_order_not_answer_order
    pool = make_pool(6)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_retirement_ignores_answers_for_questions_not_in_the_pool

**Eligible ids that are no longer in the pool are harmless.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The round result mentions question 9, which was retired in an earlier round.

Why this test exists and what it covers:

- The decision looks up pool members only; unknown ids cannot reduce the pool further.

Expected result:

Question 9 changes nothing; the pool is returned unchanged.

Failure ``:

```text
tests/test_round_engine.py:525: in test_retirement_ignores_answers_for_questions_not_in_the_pool
    pool = make_pool(5)
tests/test_round_engine.py:40: in make_pool
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_update_pool_rejects_pools_below_the_minimum

**A pool smaller than five can not be updated.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Pools of 0 and 4 items (just below the boundary).

Why this test exists and what it covers:

- True branch of 'len(pool) < 5'.

Expected result:

ValueError 'at least 5 questions'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0 | FAIL | 0.8 ms |
| 4 | FAIL | 2.0 ms |

</details>

Failure `0`:

```text
tests/test_round_engine.py:547: in test_update_pool_rejects_pools_below_the_minimum
    update_question_pool(pool, make_result((True, 1.0)))
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `4`:

```text
tests/test_round_engine.py:547: in test_update_pool_rejects_pools_below_the_minimum
    update_question_pool(pool, make_result((True, 1.0)))
tests/test_round_engine.py:403: in make_result
    return calculate_round_result(
round_engine.py:73: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```
