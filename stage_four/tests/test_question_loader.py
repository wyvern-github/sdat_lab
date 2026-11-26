"""Question loader: file, schema, and whole-bank validation for Stage Four.

Unit under test: ``question_loader.load_questions``. The Stage Four bank is
strict data: every record is validated field by field (compound decisions are
covered with MC/DC pairs) and the bank as a whole must meet its size, topic,
difficulty, and answer-balance minimums (each limit is tested one below, on,
and one above). A synthetic 144-question bank is written to temporary files;
the real shared bank is only audited, never changed.
"""

import json
from collections import Counter
from pathlib import Path

import pytest

from question_loader import (
    MINIMUM_PER_TOPIC,
    MINIMUM_PER_TOPIC_DIFFICULTY,
    MINIMUM_QUESTION_COUNT,
    OPTION_LABELS,
    SUPPORTED_DIFFICULTIES,
    SUPPORTED_TOPICS,
    QuestionDataError,
    load_questions,
)

QUESTION_FILE = Path(__file__).resolve().parents[2] / "quiz_questions.json"


def make_question(topic, difficulty, number, answer="A"):
    return {
        "question": f"{topic} {difficulty} question {number}?",
        "options": {label: f"{topic}-{number}-{label}" for label in OPTION_LABELS},
        "correct_answer": answer,
        "difficulty": difficulty,
        "topic": topic,
    }


def make_bank(total=144):
    """A valid bank of `total` questions, spread evenly over topics and levels."""
    questions = []
    for index in range(total):
        topic = SUPPORTED_TOPICS[index % len(SUPPORTED_TOPICS)]
        difficulty = SUPPORTED_DIFFICULTIES[(index // len(SUPPORTED_TOPICS)) % 3]
        question = make_question(topic, difficulty, index, OPTION_LABELS[index % 4])
        questions.append(question)
    return {"questions": questions}


def write_json(tmp_path, data, name="bank.json"):
    path = tmp_path / name
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def expect_error(tmp_path, data, match):
    with pytest.raises(QuestionDataError, match=match):
        load_questions(write_json(tmp_path, data))


# ------------------------------------------------------------------ success


def test_valid_bank_loads_unchanged(tmp_path):
    """Title: A bank that meets every rule loads exactly as written.

    Situation: A synthetic 144-question bank (6 topics x 3 levels x 8).
    Coverage: STATEMENT, BRANCH, MCDC
    Detail:
    - Runs the full success path through every per-field validation and the
      bank-level requirements.
    - MC/DC: all conditions of every compound validation decision are False,
      the base vector of each independence pair in the tests below.
    Expected: The returned list equals the file content.
    """
    data = make_bank()

    assert load_questions(write_json(tmp_path, data)) == data["questions"]


def test_str_path_and_option_order_are_handled(tmp_path):
    """Title: String paths work and option keys are normalised to A-D order.

    Situation: The first question lists its options as D, C, B, A; the path is
    passed as str.
    Coverage: EQUIVALENCE
    Detail:
    - The UI iterates labels in order; label-to-text mapping must be kept.
    Expected: Keys come back as A, B, C, D with unchanged texts.
    """
    data = make_bank()
    original = data["questions"][0]["options"]
    data["questions"][0]["options"] = {k: original[k] for k in "DCBA"}

    loaded = load_questions(str(write_json(tmp_path, data)))

    assert list(loaded[0]["options"]) == ["A", "B", "C", "D"]
    assert loaded[0]["options"] == original


def test_shared_bank_meets_every_stage_four_target():
    """Title: The repository's real bank satisfies all Stage Four rules.

    Situation: quiz_questions.json is loaded and audited.
    Coverage: INTEGRATION, BOUNDARY
    Detail:
    - Audits total size (>= 140), every topic (>= 20), every topic/difficulty
      cell (>= 5), unique prompts, and A-D balance within one question.
    Expected: All limits hold; the loader accepts the file.
    """
    questions = load_questions(QUESTION_FILE)

    assert len(questions) >= MINIMUM_QUESTION_COUNT
    assert len({q["question"].casefold() for q in questions}) == len(questions)
    topics = Counter(q["topic"] for q in questions)
    assert all(topics[t] >= MINIMUM_PER_TOPIC for t in SUPPORTED_TOPICS)
    cells = Counter((q["topic"], q["difficulty"]) for q in questions)
    assert all(
        cells[(t, d)] >= MINIMUM_PER_TOPIC_DIFFICULTY
        for t in SUPPORTED_TOPICS
        for d in SUPPORTED_DIFFICULTIES
    )
    answers = Counter(q["correct_answer"] for q in questions)
    assert max(answers.values()) - min(answers.values()) <= 1


# ------------------------------------------------------------- file / JSON


def test_missing_file_and_directory_are_unreadable(tmp_path):
    """Title: Missing files and directories raise a clear read error.

    Situation: A path that does not exist and a path that is a directory.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Both operating-system failures take the OSError branch.
    Expected: QuestionDataError 'Unable to read question file'.
    """
    for path in (tmp_path / "missing.json", tmp_path):
        with pytest.raises(QuestionDataError, match="Unable to read question file"):
            load_questions(path)


def test_invalid_utf8_is_reported(tmp_path):
    """Title: A non UTF-8 file is rejected.

    Situation: The file starts with the bytes 0xFF 0xFE.
    Coverage: BRANCH, STATEMENT
    Detail:
    - Takes the UnicodeError exception branch.
    Expected: QuestionDataError 'not valid UTF-8'.
    """
    path = tmp_path / "bank.json"
    path.write_bytes(b"\xff\xfe\x00bad")

    with pytest.raises(QuestionDataError, match="not valid UTF-8"):
        load_questions(path)


@pytest.mark.parametrize(
    "content", ['{"questions": [', "", "nope"], ids=["truncated", "empty-file", "plain-text"]
)
def test_invalid_json_reports_line_and_column(tmp_path, content):
    """Title: Malformed JSON is reported with its position.

    Situation: Truncated JSON, an empty file (lower boundary), and plain text.
    Coverage: BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Takes the JSONDecodeError branch.
    Expected: QuestionDataError 'Invalid JSON ... line N, column M'.
    """
    path = tmp_path / "bank.json"
    path.write_text(content, encoding="utf-8")

    with pytest.raises(QuestionDataError, match=r"Invalid JSON.*line \d+, column \d+"):
        load_questions(path)


@pytest.mark.parametrize("root", [[], "x", 3, None], ids=["list", "str", "int", "null"])
def test_root_must_be_an_object(tmp_path, root):
    """Title: The JSON root must be an object.

    Situation: The root is an array, string, number, or null.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of the root type check.
    Expected: QuestionDataError 'root must be a JSON object'.
    """
    expect_error(tmp_path, root, "root must be a JSON object")


@pytest.mark.parametrize(
    "data", [{}, {"questions": None}, {"questions": "x"}, {"questions": {}}],
    ids=["missing", "null", "string", "object"],
)
def test_questions_must_be_an_array(tmp_path, data):
    """Title: 'questions' must be a JSON array.

    Situation: The member is missing, null, a string, or an object.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of the 'questions is not a list' check.
    Expected: QuestionDataError "'questions' must be a JSON array".
    """
    expect_error(tmp_path, data, "must be a JSON array")


@pytest.mark.parametrize(
    ("count", "accepted"),
    [(0, False), (139, False), (140, True), (141, True)],
    ids=["empty", "one-below-minimum", "minimum", "one-above-minimum"],
)
def test_total_question_count_boundary(tmp_path, count, accepted):
    """Title: The bank needs at least 140 questions (139 fails, 140 passes).

    Situation: Banks of 0, 139, 140, and 141 questions; the 140 and 141
    banks keep every topic, difficulty, and answer-balance rule satisfied.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary values around MINIMUM_QUESTION_COUNT: just below (139), on
      (140), just above (141), plus the empty bank.
    Expected: Fewer than 140 raise 'at least 140 questions'; 140+ load.
    """
    data = make_bank(count)

    if accepted:
        assert len(load_questions(write_json(tmp_path, data))) == count
    else:
        expect_error(tmp_path, data, "at least 140 questions")


# --------------------------------------------------------------- field rules


@pytest.mark.parametrize("bad", ["text", 1, None, [], True])
def test_each_question_must_be_an_object(tmp_path, bad):
    """Title: A question that is not an object stops loading.

    Situation: The third question is a string, number, null, list, or bool.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - The loader must not skip malformed questions silently.
    Expected: QuestionDataError naming questions[2] and 'JSON object'.
    """
    data = make_bank()
    data["questions"][2] = bad

    expect_error(tmp_path, data, r"questions\[2\] must be a JSON object")


@pytest.mark.parametrize(
    "missing",
    [("question",), ("options",), ("correct_answer",), ("difficulty",), ("topic",),
     ("topic", "difficulty"), ("question", "options", "correct_answer", "difficulty", "topic")],
    ids=lambda fields: "+".join(fields),
)
def test_missing_required_fields_are_listed(tmp_path, missing):
    """Title: Every required field must be present, and missing ones are named.

    Situation: One, two, or all five required fields are removed from a record.
    Coverage: BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Boundary: exactly one missing field versus all of them. 'topic' is the
      Stage Four addition and must be required.
    Expected: Error names questions[1] and every missing field.
    """
    data = make_bank()
    for field in missing:
        del data["questions"][1][field]

    with pytest.raises(QuestionDataError) as error:
        load_questions(write_json(tmp_path, data))

    assert "questions[1]" in str(error.value)
    assert all(field in str(error.value) for field in missing)


@pytest.mark.parametrize(
    "text",
    [
        pytest.param(None, id="type-null"),
        pytest.param(7, id="type-int"),
        pytest.param(["Q"], id="type-list"),
        pytest.param("", id="content-empty"),
        pytest.param("   ", id="content-spaces"),
        pytest.param("\t\n", id="content-whitespace"),
    ],
)
def test_question_text_must_be_a_non_empty_string(tmp_path, text):
    """Title: Question text must be a string with visible characters.

    Situation: Null, number, list, empty, or whitespace-only text.
    Coverage: MCDC, BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Decision: 'not isinstance(text, str) or not text.strip()'. type-* flip
      condition 1; content-* keep it False and flip condition 2; the valid
      bank is the all-False vector.
    - Boundary: the empty string and whitespace-only strings.
    Expected: QuestionDataError 'question must be a non-empty string'.
    """
    data = make_bank()
    data["questions"][0]["question"] = text

    expect_error(tmp_path, data, r"questions\[0\]\.question must be a non-empty string")


@pytest.mark.parametrize(
    "variant", ["lowercase", "padded", "duplicate"], ids=["lower-case", "padded", "exact"]
)
def test_duplicate_question_text_is_rejected_after_normalisation(tmp_path, variant):
    """Title: Repeated prompts are rejected, ignoring case and padding.

    Situation: Question 5 repeats question 4's prompt exactly, in lower case,
    or with surrounding spaces.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of the 'already seen' check on the strip().casefold() key.
    Expected: QuestionDataError 'questions[5].question is duplicated'.
    """
    data = make_bank()
    original = data["questions"][4]["question"]
    data["questions"][5]["question"] = {
        "lowercase": original.lower(), "padded": f"  {original}  ", "duplicate": original
    }[variant]

    expect_error(tmp_path, data, r"questions\[5\]\.question is duplicated")


@pytest.mark.parametrize(
    "options",
    [
        pytest.param(None, id="type-null"),
        pytest.param([], id="type-list"),
        pytest.param("ABCD", id="type-string"),
        pytest.param({}, id="labels-empty"),
        pytest.param({"A": "a", "B": "b", "C": "c"}, id="labels-three"),
        pytest.param({"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, id="labels-five"),
        pytest.param({"a": "a", "b": "b", "c": "c", "d": "d"}, id="labels-lowercase"),
    ],
)
def test_options_must_be_exactly_the_labels_a_to_d(tmp_path, options):
    """Title: Options must be an object with exactly the labels A, B, C, D.

    Situation: Null/list/string, empty, three labels, five labels, lowercase.
    Coverage: MCDC, BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Decision: 'not isinstance(options, dict) or set(options) != labels'.
      type-* flip condition 1; labels-* flip condition 2.
    - Boundary: three labels (one too few) and five (one too many).
    Expected: QuestionDataError 'options must contain exactly the labels'.
    """
    data = make_bank()
    data["questions"][0]["options"] = options

    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")


@pytest.mark.parametrize(
    "value",
    [
        pytest.param(None, id="type-null"),
        pytest.param(5, id="type-int"),
        pytest.param(["x"], id="type-list"),
        pytest.param("", id="content-empty"),
        pytest.param("  ", id="content-spaces"),
    ],
)
@pytest.mark.parametrize("label", ["A", "D"], ids=["first-label", "last-label"])
def test_each_option_text_must_be_a_non_empty_string(tmp_path, label, value):
    """Title: Every option text must be a non-empty string.

    Situation: The first or last option is null, a number, a list, empty, or
    spaces.
    Coverage: MCDC, BRANCH, BOUNDARY
    Detail:
    - Decision: 'not isinstance(option, str) or not option.strip()'; type-*
      flip condition 1, content-* flip condition 2.
    - Boundary: first and last label (first and last loop iteration).
    Expected: QuestionDataError 'options values must be non-empty strings'.
    """
    data = make_bank()
    data["questions"][3]["options"][label] = value

    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")


@pytest.mark.parametrize(
    "duplicate", [("A", "B"), ("A", "D"), ("C", "D")], ids=["A=B", "A=D", "C=D"]
)
def test_option_texts_must_be_distinct(tmp_path, duplicate):
    """Title: Four answers must be four different texts.

    Situation: Two options share the same text, or differ only by padding.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of 'len(set(texts)) != 4' for different label pairs; one
      copy gets surrounding spaces to prove the comparison is stripped.
    Expected: QuestionDataError 'four distinct answers'.
    """
    first, second = duplicate
    data = make_bank()
    options = data["questions"][0]["options"]
    options[second] = f"  {options[first]} "

    expect_error(tmp_path, data, r"questions\[0\]\.options must contain four distinct answers")


@pytest.mark.parametrize(
    "answer",
    [
        pytest.param(None, id="type-null"),
        pytest.param(1, id="type-int"),
        pytest.param(["A"], id="type-list"),
        pytest.param("", id="label-empty"),
        pytest.param("a", id="label-lowercase"),
        pytest.param("E", id="label-after-d"),
        pytest.param("@", id="label-before-a"),
        pytest.param("AB", id="label-two-letters"),
        pytest.param(" A", id="label-padded"),
    ],
)
def test_correct_answer_must_be_one_of_a_to_d(tmp_path, answer):
    """Title: correct_answer must be exactly one of A, B, C, D.

    Situation: Null/number/list, empty, lowercase, '@' and 'E' (just outside
    the range), two letters, padded.
    Coverage: MCDC, BRANCH, BOUNDARY
    Detail:
    - Decision: 'not isinstance(value, str) or value not in labels'. type-*
      flip condition 1; label-* flip condition 2.
    - Boundary: the characters adjacent to the valid range.
    Expected: QuestionDataError 'correct_answer must be one of A, B, C, or D'.
    """
    data = make_bank()
    data["questions"][0]["correct_answer"] = answer

    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")


@pytest.mark.parametrize(
    "difficulty",
    [
        pytest.param(None, id="type-null"),
        pytest.param(1, id="type-int"),
        pytest.param(["easy"], id="type-list"),
        pytest.param("", id="value-empty"),
        pytest.param("trivial", id="value-unknown"),
        pytest.param("EASY", id="value-uppercase"),
    ],
)
def test_difficulty_must_be_easy_medium_or_hard(tmp_path, difficulty):
    """Title: difficulty must be exactly easy, medium, or hard.

    Situation: Null/number/list, empty, unknown, or upper-case text.
    Coverage: MCDC, BRANCH, EQUIVALENCE
    Detail:
    - Decision: 'not isinstance(value, str) or value not in supported'.
    Expected: QuestionDataError 'difficulty must be easy, medium, or hard'.
    """
    data = make_bank()
    data["questions"][0]["difficulty"] = difficulty

    expect_error(tmp_path, data, r"questions\[0\]\.difficulty must be easy, medium, or hard")


@pytest.mark.parametrize(
    "topic",
    [
        pytest.param(None, id="type-null"),
        pytest.param(3, id="type-int"),
        pytest.param(["testing"], id="type-list"),
        pytest.param("", id="value-empty"),
        pytest.param("databases", id="value-unknown"),
        pytest.param("Testing", id="value-capitalised"),
    ],
)
def test_topic_must_be_one_of_the_six_supported_topics(tmp_path, topic):
    """Title: topic must be one of the six supported topic keys.

    Situation: Null/number/list, empty, unknown, or capitalised text.
    Coverage: MCDC, BRANCH, EQUIVALENCE
    Detail:
    - Decision: 'not isinstance(value, str) or value not in SUPPORTED_TOPICS'.
    Expected: QuestionDataError 'topic must be one of ...' listing the keys.
    """
    data = make_bank()
    data["questions"][0]["topic"] = topic

    expect_error(tmp_path, data, r"questions\[0\]\.topic must be one of .*testing")


# -------------------------------------------------------------- bank-level


def move_questions(data, topic, new_topic, plan):
    """Move questions out of `topic`; `plan` maps difficulty -> how many."""
    remaining = dict(plan)
    for question in data["questions"]:
        wanted = remaining.get(question["difficulty"], 0)
        if question["topic"] == topic and wanted:
            question["topic"] = new_topic
            remaining[question["difficulty"]] = wanted - 1
    return data


@pytest.mark.parametrize(
    ("plan", "accepted"),
    [
        pytest.param({"easy": 1, "medium": 1, "hard": 2}, True, id="topic-has-exactly-20"),
        pytest.param({"easy": 2, "medium": 2, "hard": 1}, False, id="topic-has-19"),
    ],
)
def test_topic_minimum_boundary(tmp_path, plan, accepted):
    """Title: Every topic needs at least 20 questions (19 fails, 20 passes).

    Situation: The 24-question 'testing' topic is reduced to 20 or 19 by
    moving questions to 'git_github' (the total stays 144 and every
    topic/difficulty cell stays above its minimum).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary around MINIMUM_PER_TOPIC (20): 19 fails, 20 passes.
    Expected: 20 loads; 19 raises "Topic 'testing' must contain at least 20".
    """
    data = move_questions(make_bank(), "testing", "git_github", plan)

    if accepted:
        assert len(load_questions(write_json(tmp_path, data))) == 144
    else:
        expect_error(tmp_path, data, "Topic 'testing' must contain at least 20 questions; found 19")


@pytest.mark.parametrize(
    ("converted", "accepted"),
    [(3, True), (4, False)],
    ids=["cell-has-exactly-5", "cell-has-4"],
)
def test_topic_difficulty_minimum_boundary(tmp_path, converted, accepted):
    """Title: Each topic needs at least 5 questions per difficulty.

    Situation: 3 or 4 of the 8 'testing' hard questions are relabelled
    'medium', leaving 5 or 4 hard questions (topic total unchanged).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary around MINIMUM_PER_TOPIC_DIFFICULTY (5): 4 fails, 5 passes.
    Expected: 5 loads; 4 raises 'at least 5 hard questions; found 4'.
    """
    data = make_bank()
    for question in [q for q in data["questions"]
                     if q["topic"] == "testing" and q["difficulty"] == "hard"][:converted]:
        question["difficulty"] = "medium"

    if accepted:
        assert len(load_questions(write_json(tmp_path, data))) == 144
    else:
        expect_error(
            tmp_path, data, "Topic 'testing' must contain at least 5 hard questions; found 4"
        )


@pytest.mark.parametrize(
    "counts",
    [
        pytest.param({"A": 36, "B": 36, "C": 36, "D": 36}, id="perfect-balance"),
        pytest.param({"A": 37, "B": 36, "C": 36, "D": 36}, id="spread-1-extra-A"),
        pytest.param({"A": 36, "B": 36, "C": 36, "D": 37}, id="spread-1-extra-D"),
        pytest.param({"A": 38, "B": 36, "C": 36, "D": 36}, id="spread-2-extra-A"),
        pytest.param({"A": 37, "B": 36, "C": 36, "D": 35}, id="spread-2-two-sided"),
        pytest.param({"A": 30, "B": 40, "C": 40, "D": 36}, id="heavy-skew"),
    ],
)
def test_correct_answer_labels_must_be_balanced(tmp_path, counts):
    """Title: A-D answer counts may differ by at most one question.

    Situation: Banks whose label counts differ by 0, 1, 2 (one above the
    limit), and a heavy skew, with the extra answers on different labels.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary: max - min == 1 passes, max - min == 2 fails. Counts are set
      by rewriting the correct_answer of an otherwise valid bank whose size
      equals the sum of the counts (144-146, above the 140 minimum).
    Expected: Accepted when the spread is <= 1; otherwise 'balanced within
    one question'.
    """
    labels = [label for label, number in counts.items() for _ in range(number)]
    data = make_bank(len(labels))
    for question, label in zip(data["questions"], labels):
        question["correct_answer"] = label

    if max(counts.values()) - min(counts.values()) <= 1:
        assert len(load_questions(write_json(tmp_path, data))) == len(labels)
    else:
        expect_error(tmp_path, data, "balanced within one question")
