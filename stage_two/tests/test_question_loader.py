import json

import pytest

from question_loader import QuestionDataError, load_questions


def make_question(index):
    return {
        "question": f"Question {index}?",
        "options": {
            "A": f"Answer A{index}",
            "B": f"Answer B{index}",
            "C": f"Answer C{index}",
            "D": f"Answer D{index}",
        },
        "correct_answer": "A",
        "difficulty": ("easy", "medium", "hard")[index % 3],
    }


def valid_data():
    return {"questions": [make_question(index) for index in range(5)]}


def write_data(tmp_path, data, filename="questions.json"):
    path = tmp_path / filename
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def test_loads_valid_questions_from_json(tmp_path):
    data = valid_data()
    path = write_data(tmp_path, data)

    assert load_questions(path) == data["questions"]


def test_missing_file_raises_clear_error(tmp_path):
    with pytest.raises(QuestionDataError, match="Unable to read question file"):
        load_questions(tmp_path / "missing.json")


def test_invalid_json_raises_clear_error(tmp_path):
    path = tmp_path / "questions.json"
    path.write_text('{"questions": [', encoding="utf-8")

    with pytest.raises(QuestionDataError, match="Invalid JSON"):
        load_questions(path)


@pytest.mark.parametrize(
    "data",
    [
        [],
        {},
        {"questions": None},
        {"questions": "not a list"},
        {"questions": []},
    ],
)
def test_invalid_root_or_too_few_questions_is_rejected(tmp_path, data):
    with pytest.raises(QuestionDataError):
        load_questions(write_data(tmp_path, data))


@pytest.mark.parametrize(
    "field",
    ["question", "options", "correct_answer", "difficulty"],
)
def test_missing_question_field_is_rejected(tmp_path, field):
    data = valid_data()
    del data["questions"][0][field]

    with pytest.raises(QuestionDataError, match="questions\\[0\\]"):
        load_questions(write_data(tmp_path, data))


@pytest.mark.parametrize("text", ["", "   ", None, 42])
def test_question_text_must_be_nonempty_string(tmp_path, text):
    data = valid_data()
    data["questions"][0]["question"] = text

    with pytest.raises(QuestionDataError, match="question"):
        load_questions(write_data(tmp_path, data))


@pytest.mark.parametrize(
    "options",
    [
        None,
        {"A": "A", "B": "B", "C": "C"},
        {"A": "A", "B": "B", "C": "C", "E": "E"},
    ],
)
def test_options_must_have_exactly_labels_a_through_d(tmp_path, options):
    data = valid_data()
    data["questions"][0]["options"] = options

    with pytest.raises(QuestionDataError, match="options"):
        load_questions(write_data(tmp_path, data))


def test_option_text_must_be_nonempty_string(tmp_path):
    data = valid_data()
    data["questions"][0]["options"]["B"] = " "

    with pytest.raises(QuestionDataError, match="options"):
        load_questions(write_data(tmp_path, data))


@pytest.mark.parametrize("correct_answer", ["", "a", "E", None])
def test_correct_answer_must_be_an_a_to_d_label(tmp_path, correct_answer):
    data = valid_data()
    data["questions"][0]["correct_answer"] = correct_answer

    with pytest.raises(QuestionDataError, match="correct_answer"):
        load_questions(write_data(tmp_path, data))


@pytest.mark.parametrize("difficulty", ["", "trivial", None])
def test_difficulty_must_be_supported(tmp_path, difficulty):
    data = valid_data()
    data["questions"][0]["difficulty"] = difficulty

    with pytest.raises(QuestionDataError, match="difficulty"):
        load_questions(write_data(tmp_path, data))


def test_non_object_question_is_rejected_without_skipping(tmp_path):
    data = valid_data()
    data["questions"][3] = "malformed"

    with pytest.raises(QuestionDataError, match="questions\\[3\\]"):
        load_questions(write_data(tmp_path, data))
