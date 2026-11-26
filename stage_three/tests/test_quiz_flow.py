"""Game flow: rounds, timing, replay prompt, pool updates, and entry point.

Unit under test: ``quiz.play_round``, ``quiz.play_game``, ``quiz.main`` and
``quiz.is_correct_answer``. The clock, the shuffle function, input, and output
are all injected, so no test sleeps, depends on random order, or needs a
terminal.
"""

import builtins
import runpy
from pathlib import Path
from unittest.mock import Mock

import pytest

import quiz
from quiz import is_correct_answer, play_game, play_round
from round_engine import RoundResult, create_question_pool


def make_questions(count, difficulties=None):
    difficulties = difficulties or ["easy"] * count
    return [
        {
            "question": f"Question {i}?",
            "options": {label: f"Option {label}{i}" for label in "ABCD"},
            "correct_answer": "A",
            "difficulty": difficulties[i],
        }
        for i in range(count)
    ]


def no_shuffle(_items):
    return None


class FakeClock:
    """Returns start/end pairs so that the n-th answer takes durations[n]."""

    def __init__(self, durations):
        self.values = []
        offset = 0.0
        for duration in durations:
            self.values += [offset, offset + duration]
            offset += duration + 100.0
        self.index = 0

    def __call__(self):
        value = self.values[self.index]
        self.index += 1
        return value


class Script:
    """Answers question prompts and replay prompts from two separate scripts."""

    def __init__(self, answers, replays=()):
        self.answers = iter(answers)
        self.replays = iter(replays)
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        source = self.replays if prompt.startswith("Play again") else self.answers
        return next(source)


def console_input(prompt=""):
    return "n" if prompt.startswith("Play again") else "a"


# --------------------------------------------------------- answer checking


@pytest.mark.parametrize(
    ("answer", "correct_answer"),
    [(a, c) for a in "ABCD" for c in "ABCD"],
    ids=lambda value: str(value),
)
def test_answer_checking_matches_only_the_correct_label(answer, correct_answer):
    """Title: All 16 label/correct-label pairs are judged correctly.

    Situation: Every label typed against every correct label.
    Coverage: STATEMENT, BRANCH, EQUIVALENCE, MCDC
    Detail:
    - Single-condition decision: the equal / different cases are its
      independence pair.
    Expected: Correct exactly when the labels are identical.
    """
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)


@pytest.mark.parametrize("answer", [" b ", "b", "\tB\n", "  B", "B   "], ids=repr)
def test_answer_checking_normalises_case_and_whitespace(answer):
    """Title: Lowercase and padded labels are accepted.

    Situation: 'b', ' b ', tab/newline padded, one-sided padded.
    Coverage: EQUIVALENCE, BOUNDARY
    Detail:
    - Boundary: no, one-sided, and two-sided padding.
    Expected: Judged correct for correct label B.
    """
    assert is_correct_answer(answer, "B") is True


@pytest.mark.parametrize(
    "answer",
    ["", " ", "X", "AB", "@", "E", "`", "e", None, 1, 1.5, True, [], {}, b"B", object()],
    ids=lambda v: type(v).__name__ + (":" + repr(v) if isinstance(v, str) else ""),
)
def test_invalid_answers_are_incorrect(answer):
    """Title: Empty, out-of-range, and non-string answers are wrong.

    Situation: Text next to the A-D range and values of other types.
    Coverage: BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - True branch of the isinstance guard; boundary characters '@', 'E', '`',
      'e' just outside the label range.
    Expected: False, with no exception.
    """
    assert is_correct_answer(answer, "B") is False


# ---------------------------------------------------------------- one round


def test_round_presents_every_question_once_in_the_shuffled_order():
    """Title: A round asks each pool question once, in shuffled order.

    Situation: Five questions and a shuffle function that reverses the order.
    Coverage: STATEMENT, BRANCH, INTEGRATION
    Detail:
    - Shows the round uses the injected shuffle and that all four options are
      displayed for every question.
    Expected: Questions 4, 3, 2, 1, 0 are shown once each, in that order.
    """
    pool = create_question_pool(make_questions(5))
    output = []

    play_round(pool, None, lambda _p: "A", output.append, FakeClock([1] * 5),
               lambda items: items.reverse())

    shown = [line for line in output if line.startswith("\nQuestion ")]
    assert [line.split(": ", 1)[1] for line in shown] == [f"Question {i}?" for i in (4, 3, 2, 1, 0)]
    assert sum(line.startswith("D) Option D") for line in output) == 5


def test_timer_runs_from_display_to_submission():
    """Title: Time is measured from showing the question until the answer.

    Situation: Output, clock, and input calls are written to one event log.
    Coverage: INTEGRATION, BRANCH
    Detail:
    - Per the brief the timer starts when the question and choices are
      displayed and ends when the player submits: choices printed, then clock
      (start), then input, then clock (end).
    Expected: For every question the event order is D) line, clock, input,
    clock.
    """
    pool = create_question_pool(make_questions(5))
    events = []

    def clock():
        events.append("clock")
        return float(len(events))

    def input_fn(_prompt):
        events.append("input")
        return "A"

    play_round(pool, None, input_fn, lambda text: events.append(f"out:{text[:2]}"), clock, no_shuffle)

    start = events.index("out:D)")
    assert events[start : start + 4] == ["out:D)", "clock", "input", "clock"]
    assert events.count("clock") == 10


@pytest.mark.parametrize("answer", ["A", "X", "", None, 7], ids=["correct", "wrong", "empty", "none", "int"])
def test_elapsed_time_is_recorded_for_every_kind_of_answer(answer):
    """Title: Correct, wrong, empty, and invalid answers are all timed.

    Situation: A five-question round where the first answer is of each kind.
    Coverage: EQUIVALENCE, BOUNDARY
    Detail:
    - The brief requires timing incorrect and invalid selections as well.
    - Boundary: an answer taking 0 s is recorded as exactly 0.0.
    Expected: Elapsed times 0.0, 2.5, 2.5, 2.5, 2.5 and the right correctness.
    """
    pool = create_question_pool(make_questions(5))
    answers = iter([answer, "A", "A", "A", "A"])

    result = play_round(pool, None, lambda _p: next(answers), lambda _t: None,
                        FakeClock([0, 2.5, 2.5, 2.5, 2.5]), no_shuffle)

    assert [r.elapsed_seconds for r in result.records] == [0.0, 2.5, 2.5, 2.5, 2.5]
    assert result.records[0].correct is (answer == "A")


def test_round_summary_lines_show_counts_weighted_score_and_average_time():
    """Title: The round ends with the correct count, weighted score, and time.

    Situation: Five easy/medium/hard questions; 3 right, 2 wrong, times 1-5 s.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Round header, per-question feedback, and the three summary lines.
    Expected: 'Round 1', 'You answered 3 out of 5 questions correctly.',
    'Weighted score: 4 out of 9 (44%).', 'Average response time: 3.00 seconds.'
    """
    questions = make_questions(5, ["easy", "medium", "hard", "easy", "medium"])
    pool = create_question_pool(questions)
    answers = iter(["A", "X", "X", "A", "A"])
    output = []

    result = play_round(pool, None, lambda _p: next(answers), output.append,
                        FakeClock([1, 2, 3, 4, 5]), no_shuffle)

    assert (result.correct_count, result.earned_points, result.maximum_points) == (3, 4, 9)
    assert "\nRound 1" in output
    assert "\nYou answered 3 out of 5 questions correctly." in output
    assert "Weighted score: 4 out of 9 (44%)." in output
    assert "Average response time: 3.00 seconds." in output
    assert output.count("Correct!") == 3
    assert "Not quite. The correct answer is A) Option A1." in output


def test_later_round_weights_come_from_the_previous_round_only():
    """Title: Weights in round 2 depend on how round 1 went.

    Situation: Round 1: question 0 missed, question 1 right but exactly 10 s,
    question 2 right at 9.99 s, others right and fast. Round 2 is all right.
    Coverage: MCDC, BOUNDARY, INTEGRATION
    Detail:
    - Missed -> +1, 10.0 s -> +1, 9.99 s -> +0 (the slow-answer boundary),
      through the real round loop and the previous-round lookup.
    Expected: Round-2 weights are 2, 2, 1, 1, 1 for five easy questions.
    """
    pool = create_question_pool(make_questions(5))
    first_answers = iter(["X", "A", "A", "A", "A"])
    first = play_round(pool, None, lambda _p: next(first_answers), lambda _t: None,
                       FakeClock([1, 10.0, 9.99, 1, 1]), no_shuffle)

    second = play_round(pool, first, lambda _p: "A", lambda _t: None,
                        FakeClock([1] * 5), no_shuffle, round_number=2)

    assert [r.weight for r in first.records] == [1, 1, 1, 1, 1]
    assert [r.weight for r in second.records] == [2, 2, 1, 1, 1]


def test_previous_round_without_a_matching_question_keeps_base_weights():
    """Title: A question absent from the previous round gets its base weight.

    Situation: The previous round only contains questions 0 and 1 (both
    missed); the current round asks questions 0-4.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - The previous-record lookup returns None for ids 2-4.
    Expected: Weights 2, 2, 1, 1, 1.
    """
    pool = create_question_pool(make_questions(5))
    seed = play_round(pool, None, lambda _p: "X", lambda _t: None, FakeClock([1] * 5), no_shuffle)
    previous = RoundResult(seed.records[:2], 1.0, 0, 0, 2)

    result = play_round(pool, previous, lambda _p: "A", lambda _t: None,
                        FakeClock([1] * 5), no_shuffle, round_number=2)

    assert [r.weight for r in result.records] == [2, 2, 1, 1, 1]


def test_round_label_uses_the_given_round_number():
    """Title: The round header shows the supplied round number.

    Situation: A round played with round_number=3.
    Coverage: STATEMENT
    Detail:
    - Display-only parameter; protects the header text.
    Expected: 'Round 3' header is printed.
    """
    output = []

    play_round(create_question_pool(make_questions(5)), None, lambda _p: "A", output.append,
               FakeClock([1] * 5), no_shuffle, round_number=3)

    assert "\nRound 3" in output


def test_round_uses_real_clock_random_shuffle_and_console_by_default(monkeypatch, capsys):
    """Title: Default clock, shuffle, input, and output are the real ones.

    Situation: No injected functions; input() is patched to answer 'a'.
    Coverage: BRANCH, STATEMENT
    Detail:
    - True branches of both 'is None' defaults and the default argument values
      time.monotonic and random.shuffle.
    Expected: The round completes with five records of non-negative time and
    every question appears exactly once (order is not asserted).
    """
    monkeypatch.setattr(builtins, "input", console_input)

    result = play_round(create_question_pool(make_questions(5)))

    assert sorted(r.question.question_id for r in result.records) == [0, 1, 2, 3, 4]
    assert all(r.elapsed_seconds >= 0 for r in result.records)
    assert "Round 1" in capsys.readouterr().out


@pytest.mark.parametrize("inject", ["input", "output"])
def test_round_defaults_are_independent(monkeypatch, capsys, inject):
    """Title: Injecting only input or only output keeps the other default.

    Situation: Either input_fn or output_fn is given, not both.
    Coverage: BRANCH, MCDC
    Detail:
    - Two separate single-condition decisions each flipped while the other is
      fixed (independence pairs).
    Expected: The injected function is used, the other falls back to console.
    """
    monkeypatch.setattr(builtins, "input", console_input)
    collected = []
    kwargs = {"input_fn": lambda _p: "a"} if inject == "input" else {"output_fn": collected.append}

    play_round(create_question_pool(make_questions(5)), None, clock=FakeClock([1] * 5),
               shuffle_fn=no_shuffle, **kwargs)

    printed = capsys.readouterr().out
    if inject == "input":
        assert "Round 1" in printed
    else:
        assert "\nRound 1" in collected and printed == ""


# ----------------------------------------------------------------- game loop


def test_declining_replay_finishes_after_one_round():
    """Title: Answering 'n' after the first round ends the game.

    Situation: Five questions, one round, replay answer 'n'.
    Coverage: STATEMENT, BRANCH
    Detail:
    - Takes the 'player declines' branch; the replay prompt is asked once.
    Expected: One RoundResult is returned and the welcome text appears once.
    """
    script = Script(["A"] * 5, ["n"])
    output = []

    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)

    assert len(results) == 1
    assert output.count("Welcome to the quiz!") == 1
    assert sum(p.startswith("Play again") for p in script.prompts) == 1


@pytest.mark.parametrize("reply", ["y", "Y", "yes", "YES", " Yes ", "\ty\n"], ids=repr)
def test_affirmative_replies_start_another_round(reply):
    """Title: y/yes in any case or spacing starts a new round.

    Situation: The player answers the replay prompt affirmatively, then quits.
    Coverage: EQUIVALENCE, BRANCH
    Detail:
    - Equivalence class of affirmative inputs (case and whitespace variants).
    Expected: Two rounds are played.
    """
    script = Script(["A"] * 10, [reply, "n"])

    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 10), no_shuffle)

    assert len(results) == 2


@pytest.mark.parametrize("reply", ["n", "N", "no", "NO", " No ", "\tn\n"], ids=repr)
def test_negative_replies_end_the_game(reply):
    """Title: n/no in any case or spacing ends the game.

    Situation: The player answers the replay prompt negatively.
    Coverage: EQUIVALENCE, BRANCH
    Detail:
    - Equivalence class of negative inputs (case and whitespace variants).
    Expected: Exactly one round is played.
    """
    script = Script(["A"] * 5, [reply])

    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)

    assert len(results) == 1


@pytest.mark.parametrize(
    "invalid",
    ["", " ", "maybe", "yy", "ye", "nn", "y n", "1", None, 1, [], b"y"],
    ids=lambda v: type(v).__name__ + (":" + repr(v) if isinstance(v, str) else ""),
)
def test_invalid_replay_answers_are_asked_again(invalid):
    """Title: An unclear replay answer is rejected and the prompt repeats.

    Situation: The first replay answer is empty, partial, ambiguous, or of a
    non-string type; the second is 'n'.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Covers the fall-through of both accept lists and the non-string branch.
    - The prompt (unlike a question) is asked again until it is understood.
    Expected: 'Please answer yes or no.' is shown once; the prompt is asked
    twice; one round is returned.
    """
    script = Script(["A"] * 5, [invalid, "n"])
    output = []

    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)

    assert len(results) == 1
    assert output.count("Please answer yes or no.") == 1
    assert sum(p.startswith("Play again") for p in script.prompts) == 2


def test_fast_correct_questions_are_retired_but_five_always_remain():
    """Title: Retirement shrinks the pool to exactly five, never below.

    Situation: Eight questions; all answered correctly, four fast (1 s) and
    four slow (9 s), so four questions are eligible but only three may leave.
    Coverage: BOUNDARY, INTEGRATION
    Detail:
    - Boundary of the five-question minimum within a real two-round game.
    - Retired questions are the earliest eligible ones in pool order (ids 0-2).
    Expected: Round 2 has exactly five questions (ids 3-7) and the retirement
    message reports 3 retired and 5 remaining.
    """
    script = Script(["A"] * 13, ["y", "n"])
    output = []
    clock = FakeClock([1, 1, 1, 1, 9, 9, 9, 9] + [1] * 5)

    results = play_game(make_questions(8), script, output.append, clock, no_shuffle)

    assert [len(r.records) for r in results] == [8, 5]
    assert [r.question.question_id for r in results[1].records] == [3, 4, 5, 6, 7]
    assert "Retired 3 question(s); 5 remain for the next round." in output


def test_retired_questions_never_return_in_later_rounds():
    """Title: A retired question stays out in all following rounds.

    Situation: Six questions; question 0 is fast and eligible in round 1; two
    more rounds follow.
    Coverage: INTEGRATION, EQUIVALENCE
    Detail:
    - Pool state is carried across rounds (6 -> 5 -> 5).
    Expected: Round sizes 6, 5, 5 and question 0 absent from rounds 2 and 3.
    """
    script = Script(["A"] * 16, ["y", "y", "n"])
    clock = FakeClock([1, 9, 9, 9, 9, 9] + [1] * 10)

    results = play_game(make_questions(6), script, lambda _t: None, clock, no_shuffle)

    assert [len(r.records) for r in results] == [6, 5, 5]
    assert all(r.question.question_id != 0 for r in results[1].records + results[2].records)


def test_five_question_pool_is_never_reduced():
    """Title: With exactly five questions nothing can be retired.

    Situation: Five questions, mixed fast/slow correct answers, two rounds.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary: pool size equals the minimum.
    Expected: Both rounds contain five questions and 0 are retired.
    """
    script = Script(["A"] * 10, ["y", "n"])
    output = []

    results = play_game(make_questions(5), script, output.append,
                        FakeClock([1, 1, 1, 9, 9] + [1] * 5), no_shuffle)

    assert [len(r.records) for r in results] == [5, 5]
    assert "Retired 0 question(s); 5 remain for the next round." in output


def test_weights_depend_only_on_the_immediately_previous_round():
    """Title: A penalty lasts one round; round 3 reverts if round 2 was good.

    Situation: Question 0 is missed in round 1, answered fast and right in
    round 2, and asked again in round 3.
    Coverage: BOUNDARY, INTEGRATION
    Detail:
    - Verifies 'determine the weight from the immediately previous round':
      round 2 weight 2, round 3 weight back to 1.
    Expected: Question 0 weights over the rounds are 1, 2, 1.
    """
    script = Script(["X", "A", "A", "A", "A"] + ["A"] * 10, ["y", "y", "n"])

    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 15), no_shuffle)

    weights = [
        next(r.weight for r in round_result.records if r.question.question_id == 0)
        for round_result in results
    ]
    assert weights == [1, 2, 1]


def test_game_needs_at_least_five_questions():
    """Title: The game refuses to start with fewer than five questions.

    Situation: Four questions (one below the boundary).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - The pool factory enforces the minimum before any prompt is shown.
    Expected: ValueError 'at least 5 questions' and no input requested.
    """
    input_fn = Mock()

    with pytest.raises(ValueError, match="at least 5 questions"):
        play_game(make_questions(4), input_fn, lambda _t: None)

    input_fn.assert_not_called()


def test_pool_falling_below_five_is_a_hard_error(monkeypatch):
    """Title: A defective pool update is caught before the next round.

    Situation: update_question_pool is replaced by a faulty stub returning four
    questions.
    Coverage: BRANCH, BOUNDARY
    Detail:
    - Defensive guard in play_game; unreachable with the real engine, so the
      engine function is patched to prove the guard works.
    Expected: RuntimeError 'five-question minimum' instead of a short round.
    """
    monkeypatch.setattr(quiz, "update_question_pool", lambda pool, _result: pool[:4])
    script = Script(["A"] * 5, ["y"])

    with pytest.raises(RuntimeError, match="five-question minimum"):
        play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)


def test_game_uses_console_and_real_services_by_default(monkeypatch, capsys):
    """Title: Without injected functions the game runs on the real console.

    Situation: input() is patched to answer 'a' to questions and 'n' to replay.
    Coverage: BRANCH, STATEMENT
    Detail:
    - True branches of the defaults in play_game.
    Expected: One round, welcome text printed on stdout.
    """
    monkeypatch.setattr(builtins, "input", console_input)

    results = play_game(make_questions(5))

    assert len(results) == 1
    assert "Welcome to the quiz!" in capsys.readouterr().out


@pytest.mark.parametrize("inject", ["input", "output"])
def test_game_defaults_are_independent(monkeypatch, capsys, inject):
    """Title: Injecting one of input/output keeps the other default.

    Situation: Only input_fn or only output_fn is given to play_game.
    Coverage: BRANCH, MCDC
    Detail:
    - Two single-condition decisions, each flipped while the other is fixed.
    Expected: The injected function is used, the other uses the console.
    """
    monkeypatch.setattr(builtins, "input", console_input)
    collected = []
    kwargs = (
        {"input_fn": Script(["A"] * 5, ["n"])} if inject == "input" else {"output_fn": collected.append}
    )

    play_game(make_questions(5), clock=FakeClock([1] * 5), shuffle_fn=no_shuffle, **kwargs)

    printed = capsys.readouterr().out
    if inject == "input":
        assert "Welcome to the quiz!" in printed
    else:
        assert "Welcome to the quiz!" in collected and printed == ""


# ------------------------------------------------------------------- main


def test_main_plays_the_shared_question_file_from_any_directory(monkeypatch, tmp_path):
    """Title: main() loads quiz_questions.json independent of the cwd.

    Situation: The working directory is a temporary folder; play_game is a stub.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Guards against a cwd-relative default file path.
    Expected: Exit code 0 and at least five questions are passed on.
    """
    played = []
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(quiz, "play_game", lambda questions: played.extend(questions))

    assert quiz.main() == 0
    assert len(played) >= 5


def test_main_reports_question_file_errors(monkeypatch, capsys, tmp_path):
    """Title: A bad question file stops startup with exit code 1.

    Situation: DEFAULT_QUESTION_FILE points to a missing file.
    Coverage: BRANCH, STATEMENT
    Detail:
    - Takes the QuestionDataError branch of main().
    Expected: Exit 1, error on stderr, no game started.
    """
    started = Mock()
    monkeypatch.setattr(quiz, "DEFAULT_QUESTION_FILE", tmp_path / "missing.json")
    monkeypatch.setattr(quiz, "play_game", started)

    assert quiz.main() == 1
    assert "Error loading quiz questions" in capsys.readouterr().err
    started.assert_not_called()


@pytest.mark.parametrize("error", [EOFError, KeyboardInterrupt])
def test_main_cancels_cleanly_on_eof_or_interrupt(monkeypatch, capsys, error):
    """Title: Ctrl+D / Ctrl+C ends the game without a traceback.

    Situation: play_game raises EOFError or KeyboardInterrupt.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Takes the except branch for both exception types.
    Expected: 'Quiz cancelled.' and exit code 1.
    """
    monkeypatch.setattr(quiz, "play_game", Mock(side_effect=error))

    assert quiz.main() == 1
    assert "Quiz cancelled." in capsys.readouterr().out


def test_module_runs_as_a_script(monkeypatch, capsys):
    """Title: Running quiz.py as a script plays and exits with code 0.

    Situation: The file is run like 'python quiz.py'; input is patched.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Executes the __main__ guard and SystemExit(main()).
    Expected: SystemExit code 0 and a weighted score printed.
    """
    monkeypatch.setattr(builtins, "input", console_input)

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(Path(quiz.__file__)), run_name="__main__")

    assert exit_info.value.code == 0
    assert "Weighted score:" in capsys.readouterr().out
