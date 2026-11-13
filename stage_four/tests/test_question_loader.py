import json
from collections import Counter
from pathlib import Path

import pytest

from question_loader import (
    MINIMUM_PER_TOPIC,
    MINIMUM_QUESTION_COUNT,
    SUPPORTED_TOPICS,
    QuestionDataError,
    load_questions,
)


QUESTION_FILE = Path(__file__).resolve().parents[2] / "quiz_questions.json"


def valid_data():
    return json.loads(QUESTION_FILE.read_text(encoding="utf-8"))


def write_data(tmp_path, data):
    path = tmp_path / "questions.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def test_shared_bank_meets_stage_four_topic_and_answer_targets():
    questions = load_questions(QUESTION_FILE)
    topic_counts = Counter(question["topic"] for question in questions)
    answer_counts = Counter(question["correct_answer"] for question in questions)

    assert len(questions) >= MINIMUM_QUESTION_COUNT
    assert set(topic_counts) == set(SUPPORTED_TOPICS)
    assert all(count >= MINIMUM_PER_TOPIC for count in topic_counts.values())
    assert max(answer_counts.values()) - min(answer_counts.values()) <= 1


def test_missing_file_and_invalid_json_raise_clear_errors(tmp_path):
    with pytest.raises(QuestionDataError, match="Unable to read question file"):
        load_questions(tmp_path / "missing.json")

    path = tmp_path / "malformed.json"
    path.write_text("{", encoding="utf-8")
    with pytest.raises(QuestionDataError, match="Invalid JSON"):
        load_questions(path)


@pytest.mark.parametrize(
    "data",
    [[], {}, {"questions": None}, {"questions": "not a list"}],
)
def test_invalid_root_or_questions_field_is_rejected(tmp_path, data):
    with pytest.raises(QuestionDataError):
        load_questions(write_data(tmp_path, data))


def test_bank_below_minimum_total_is_rejected(tmp_path):
    data = valid_data()
    data["questions"] = data["questions"][: MINIMUM_QUESTION_COUNT - 1]

    with pytest.raises(QuestionDataError, match="at least 140"):
        load_questions(write_data(tmp_path, data))


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("topic", None),
        ("topic", "unknown"),
        ("difficulty", "trivial"),
        ("correct_answer", "E"),
    ],
)
def test_unsupported_question_fields_are_rejected(tmp_path, field, value):
    data = valid_data()
    data["questions"][0][field] = value

    with pytest.raises(QuestionDataError, match=field):
        load_questions(write_data(tmp_path, data))


def test_missing_topic_is_rejected(tmp_path):
    data = valid_data()
    del data["questions"][0]["topic"]

    with pytest.raises(QuestionDataError, match="topic"):
        load_questions(write_data(tmp_path, data))


def test_duplicate_question_text_and_duplicate_options_are_rejected(tmp_path):
    data = valid_data()
    data["questions"][1]["question"] = data["questions"][0]["question"].upper()
    with pytest.raises(QuestionDataError, match="duplicated"):
        load_questions(write_data(tmp_path, data))

    data = valid_data()
    data["questions"][0]["options"]["B"] = data["questions"][0]["options"]["A"]
    with pytest.raises(QuestionDataError, match="distinct"):
        load_questions(write_data(tmp_path, data))


def test_topic_minimum_and_per_topic_difficulty_coverage_are_enforced(tmp_path):
    data = valid_data()
    for question in data["questions"]:
        if question["topic"] == "c_programming":
            question["topic"] = "testing"
    with pytest.raises(QuestionDataError, match="c_programming"):
        load_questions(write_data(tmp_path, data))

    data = valid_data()
    for question in data["questions"]:
        if question["topic"] == "testing" and question["difficulty"] == "easy":
            question["difficulty"] = "medium"
    with pytest.raises(QuestionDataError, match="testing.*easy"):
        load_questions(write_data(tmp_path, data))


def test_correct_answer_labels_must_be_balanced(tmp_path):
    data = valid_data()
    for question in data["questions"][:12]:
        question["correct_answer"] = "A"

    with pytest.raises(QuestionDataError, match="balanced"):
        load_questions(write_data(tmp_path, data))
