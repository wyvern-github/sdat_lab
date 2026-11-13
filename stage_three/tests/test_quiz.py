import itertools

import pytest

import quiz
from quiz import play_game, play_round
from round_engine import create_question_pool


def make_questions(count=5):
    return [
        {
            "question": f"Question {index}?",
            "options": {
                "A": f"Right {index}",
                "B": f"Wrong B{index}",
                "C": f"Wrong C{index}",
                "D": f"Wrong D{index}",
            },
            "correct_answer": "A",
            "difficulty": ("easy", "medium", "hard")[index % 3],
        }
        for index in range(count)
    ]


def test_play_round_shuffles_once_and_records_timing_and_invalid_answers():
    pool = create_question_pool(make_questions())
    answers = iter(["A", "invalid", "A", "A", "A"])
    timestamps = iter([0, 1, 2, 4, 6, 9, 10, 14, 15, 20])
    output = []

    result = play_round(
        pool,
        input_fn=lambda _prompt: next(answers),
        output_fn=output.append,
        clock=lambda: next(timestamps),
        shuffle_fn=lambda questions: questions.reverse(),
    )

    assert [record.question.question_id for record in result.records] == [
        4,
        3,
        2,
        1,
        0,
    ]
    assert [record.elapsed_seconds for record in result.records] == [1, 2, 3, 4, 5]
    assert [record.correct for record in result.records] == [
        True,
        False,
        True,
        True,
        True,
    ]
    assert result.average_response_time == pytest.approx(3.0)
    assert [record.weight for record in result.records] == [2, 1, 3, 2, 1]
    assert any("Question 1: Question 4?" in message for message in output)
    assert "Not quite. The correct answer is A) Right 3." in output
    assert "Weighted score: 8 out of 9 (89%)." in output
    assert "Average response time: 3.00 seconds." in output


def test_play_game_replays_with_updated_pool_and_never_returns_retired_questions():
    questions = make_questions(6)
    answer_inputs = iter(["A"] * 6 + ["y"] + ["invalid"] * 5 + ["n"])
    timestamps = iter(
        [
            0,
            1,
            2,
            4,
            6,
            9,
            10,
            14,
            15,
            20,
            21,
            31,
            30,
            31,
            32,
            33,
            34,
            35,
            36,
            37,
            38,
            39,
        ]
    )
    shuffled_rounds = []
    output = []
    prompts = []

    def track_shuffle(items):
        shuffled_rounds.append([item.question_id for item in items])

    def input_answer(prompt):
        prompts.append(prompt)
        return next(answer_inputs)

    results = play_game(
        questions,
        input_fn=input_answer,
        output_fn=output.append,
        clock=lambda: next(timestamps),
        shuffle_fn=track_shuffle,
    )

    assert len(results) == 2
    assert [len(result.records) for result in results] == [6, 5]
    assert shuffled_rounds == [[0, 1, 2, 3, 4, 5], [1, 2, 3, 4, 5]]
    assert [record.question.question_id for record in results[1].records] == [
        1,
        2,
        3,
        4,
        5,
    ]
    assert [record.weight for record in results[1].records] == [2, 3, 1, 2, 4]
    assert results[1].maximum_points == 12
    assert prompts.count("Play again? (y/n): ") == 2
    assert "Weighted score: 0 out of 12 (0%)." in output


def test_invalid_replay_answer_is_reprompted():
    inputs = iter(["A"] * 5 + ["maybe", "n"])
    timestamps = itertools.count()
    output = []

    results = play_game(
        make_questions(),
        input_fn=lambda _prompt: next(inputs),
        output_fn=output.append,
        clock=lambda: float(next(timestamps)),
        shuffle_fn=lambda _items: None,
    )

    assert len(results) == 1
    assert "Please answer yes or no." in output


def test_main_loads_shared_question_file_from_an_unrelated_working_directory(
    monkeypatch, tmp_path
):
    loaded_questions = []
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(
        quiz,
        "play_game",
        lambda questions, **_kwargs: loaded_questions.extend(questions),
    )

    assert quiz.main() == 0
    assert len(loaded_questions) >= 5


def test_main_reports_shared_question_file_errors_without_starting_game(
    monkeypatch, capsys, tmp_path
):
    started = []
    monkeypatch.setattr(quiz, "DEFAULT_QUESTION_FILE", tmp_path / "missing.json")
    monkeypatch.setattr(
        quiz,
        "play_game",
        lambda *_args, **_kwargs: started.append(True),
    )

    assert quiz.main() == 1
    assert "Error loading quiz questions" in capsys.readouterr().err
    assert started == []
