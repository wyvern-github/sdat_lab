# Stage One - test report

**Result: FAILED**  
1 of 152 test executions passed (0.7%). 151 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:54:27 CET |
| Git revision | f29345b |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 1.24 s |
| Test cases (functions) | 19 |
| Test executions (incl. parameter sets) | 152 |

Full reports of this run: [HTML](stage_one_test_report.html), [PDF](stage_one_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 1 | `....................` 0.7% |
| FAIL | 151 | `####################` 99.3% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `####################` 100.0% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (0/0 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_one/quiz.py | 18/18 | 2/2 | 0/0 |

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_answer_checking](groups/test_answer_checking.md) | 5 | 118 | 0 | 118 | 0 | 0 | FAIL |
| [test_quiz_flow](groups/test_quiz_flow.md) | 10 | 22 | 0 | 22 | 0 | 0 | FAIL |
| [test_scoring_and_data](groups/test_scoring_and_data.md) | 4 | 12 | 1 | 11 | 0 | 0 | FAIL |

Group descriptions:

- **test_answer_checking**: 0 of 118 executions passed across 5 test cases. Not successful: test_every_label_is_matched_against_every_correct_label, test_case_and_surrounding_whitespace_are_ignored, test_malformed_text_is_never_correct, test_characters_adjacent_to_the_label_range_are_rejected, test_non_string_answers_are_incorrect_without_exception.
- **test_quiz_flow**: 0 of 22 executions passed across 10 test cases. Not successful: test_full_quiz_shows_choices_feedback_and_final_score, test_wrong_answer_reveals_the_correct_choice_for_every_label, test_empty_quiz_reports_zero_out_of_zero, test_single_question_quiz_is_the_smallest_non_empty_boundary, test_non_string_input_scores_wrong_and_is_asked_only_once, test_default_input_and_output_use_the_console, test_each_default_is_independent_of_the_other, test_main_returns_zero_after_a_completed_quiz, test_main_cancels_cleanly_when_input_ends_or_is_interrupted, test_module_runs_as_a_script.
- **test_scoring_and_data**: 1 of 12 executions passed across 4 test cases. Not successful: test_calculate_score_counts_correct_and_total, test_calculate_score_accepts_a_one_shot_iterator, test_built_in_questions_meet_the_brief.

## Test cases by coverage technique

| Technique | Test cases | Executions | Description |
| --- | ---: | ---: | --- |
| STATEMENT | 8 | 41 | Executes every statement of the unit under test at least once. |
| BRANCH | 11 | 107 | Takes both the true and the false outcome of a decision. |
| MCDC | 2 | 13 | Modified condition/decision coverage: shows that one condition independently changes the decision outcome (an independence pair). |
| BOUNDARY | 7 | 103 | Exercises values on, just below, and just above a limit. |
| EQUIVALENCE | 12 | 144 | Represents a whole class of inputs that must behave alike. |
| INTEGRATION | 3 | 10 | Exercises several units or the user interface together. |

## Unsuccessful tests

- `test_answer_checking::test_every_label_is_matched_against_every_correct_label`
  - `A-A`: failed
  - `A-B`: failed
  - `A-C`: failed
  - `A-D`: failed
  - `B-A`: failed
  - `B-B`: failed
  - `B-C`: failed
  - `B-D`: failed
  - `C-A`: failed
  - `C-B`: failed
  - `C-C`: failed
  - `C-D`: failed
  - `D-A`: failed
  - `D-B`: failed
  - `D-C`: failed
  - `D-D`: failed
- `test_answer_checking::test_case_and_surrounding_whitespace_are_ignored`
  - `'{lower}'-'A'`: failed
  - `' {lower} '-'A'`: failed
  - `'\\t{upper}\\n'-'A'`: failed
  - `'  {upper}'-'A'`: failed
  - `'{lower}   '-'A'`: failed
  - `'\\n\\n{lower}\\r\\n'-'A'`: failed
  - `'{lower}'-'B'`: failed
  - `' {lower} '-'B'`: failed
  - `'\\t{upper}\\n'-'B'`: failed
  - `'  {upper}'-'B'`: failed
  - `'{lower}   '-'B'`: failed
  - `'\\n\\n{lower}\\r\\n'-'B'`: failed
  - `'{lower}'-'C'`: failed
  - `' {lower} '-'C'`: failed
  - `'\\t{upper}\\n'-'C'`: failed
  - `'  {upper}'-'C'`: failed
  - `'{lower}   '-'C'`: failed
  - `'\\n\\n{lower}\\r\\n'-'C'`: failed
  - `'{lower}'-'D'`: failed
  - `' {lower} '-'D'`: failed
  - `'\\t{upper}\\n'-'D'`: failed
  - `'  {upper}'-'D'`: failed
  - `'{lower}   '-'D'`: failed
  - `'\\n\\n{lower}\\r\\n'-'D'`: failed
- `test_answer_checking::test_malformed_text_is_never_correct`
  - `''-A`: failed
  - `''-B`: failed
  - `''-C`: failed
  - `''-D`: failed
  - `' '-A`: failed
  - `' '-B`: failed
  - `' '-C`: failed
  - `' '-D`: failed
  - `'\\t\\n'-A`: failed
  - `'\\t\\n'-B`: failed
  - `'\\t\\n'-C`: failed
  - `'\\t\\n'-D`: failed
  - `'X'-A`: failed
  - `'X'-B`: failed
  - `'X'-C`: failed
  - `'X'-D`: failed
  - `'AA'-A`: failed
  - `'AA'-B`: failed
  - `'AA'-C`: failed
  - `'AA'-D`: failed
  - `'A B'-A`: failed
  - `'A B'-B`: failed
  - `'A B'-C`: failed
  - `'A B'-D`: failed
  - `'A!'-A`: failed
  - `'A!'-B`: failed
  - `'A!'-C`: failed
  - `'A!'-D`: failed
  - `'1'-A`: failed
  - `'1'-B`: failed
  - `'1'-C`: failed
  - `'1'-D`: failed
  - `'AB'-A`: failed
  - `'AB'-B`: failed
  - `'AB'-C`: failed
  - `'AB'-D`: failed
  - `'ab'-A`: failed
  - `'ab'-B`: failed
  - `'ab'-C`: failed
  - `'ab'-D`: failed
  - `'a.'-A`: failed
  - `'a.'-B`: failed
  - `'a.'-C`: failed
  - `'a.'-D`: failed
  - `'(a)'-A`: failed
  - `'(a)'-B`: failed
  - `'(a)'-C`: failed
  - `'(a)'-D`: failed
  - `'\uff41'-A`: failed
  - `'\uff41'-B`: failed
  - `'\uff41'-C`: failed
  - `'\uff41'-D`: failed
  - `'\uff21'-A`: failed
  - `'\uff21'-B`: failed
  - `'\uff21'-C`: failed
  - `'\uff21'-D`: failed
  - `'\xe9'-A`: failed
  - `'\xe9'-B`: failed
  - `'\xe9'-C`: failed
  - `'\xe9'-D`: failed
- `test_answer_checking::test_characters_adjacent_to_the_label_range_are_rejected`
  - `@`: failed
  - `E`: failed
  - ```: failed
  - `e`: failed
  - `Z`: failed
  - `[`: failed
  - `/`: failed
- `test_answer_checking::test_non_string_answers_are_incorrect_without_exception`
  - `none`: failed
  - `integer`: failed
  - `zero`: failed
  - `float`: failed
  - `boolean`: failed
  - `list`: failed
  - `list-with-label`: failed
  - `dict`: failed
  - `tuple`: failed
  - `bytes`: failed
  - `object`: failed
- `test_quiz_flow::test_full_quiz_shows_choices_feedback_and_final_score`
  - `no parameters`: failed
- `test_quiz_flow::test_wrong_answer_reveals_the_correct_choice_for_every_label`
  - `A`: failed
  - `B`: failed
  - `C`: failed
  - `D`: failed
- `test_quiz_flow::test_empty_quiz_reports_zero_out_of_zero`
  - `no parameters`: failed
- `test_quiz_flow::test_single_question_quiz_is_the_smallest_non_empty_boundary`
  - `no parameters`: failed
- `test_quiz_flow::test_non_string_input_scores_wrong_and_is_asked_only_once`
  - `none`: failed
  - `int`: failed
  - `float`: failed
  - `bool`: failed
  - `list`: failed
  - `dict`: failed
  - `bytes`: failed
  - `object`: failed
- `test_quiz_flow::test_default_input_and_output_use_the_console`
  - `no parameters`: failed
- `test_quiz_flow::test_each_default_is_independent_of_the_other`
  - `default-input-only`: failed
  - `default-output-only`: failed
- `test_quiz_flow::test_main_returns_zero_after_a_completed_quiz`
  - `no parameters`: failed
- `test_quiz_flow::test_main_cancels_cleanly_when_input_ends_or_is_interrupted`
  - `EOFError`: failed
  - `KeyboardInterrupt`: failed
- `test_quiz_flow::test_module_runs_as_a_script`
  - `no parameters`: failed
- `test_scoring_and_data::test_calculate_score_counts_correct_and_total`
  - `empty-quiz`: failed
  - `one-correct`: failed
  - `one-wrong`: failed
  - `mixed-two`: failed
  - `all-wrong`: failed
  - `all-correct`: failed
  - `alternating`: failed
  - `last-only`: failed
  - `first-only`: failed
- `test_scoring_and_data::test_calculate_score_accepts_a_one_shot_iterator`
  - `no parameters`: failed
- `test_scoring_and_data::test_built_in_questions_meet_the_brief`
  - `no parameters`: failed
