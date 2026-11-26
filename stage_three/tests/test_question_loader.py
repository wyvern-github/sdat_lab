"""Question loader: reading and strictly validating the JSON question file.

Unit under test: ``question_loader.load_questions``. Every validation rule has
its own decision, so the tests give each condition of each compound decision a
pair of cases that flips only that condition (MC/DC), cover both outcomes of
every branch, and test the boundary of the five-question minimum. Temporary
files are used; the real bank is only read, never changed.
"""

import copy
import json
from pathlib import Path

import pytest

from question_loader import QuestionDataError, load_questions

QUESTION_FILE = Path(__file__).resolve().parents[2] / "quiz_questions.json"


def make_question(index=0):
    return {
        "question": f"Question {index}?",
        "options": {
            "A": f"Answer A{index}",
            "B": f"Answer B{index}",
            "C": f"Answer C{index}",
            "D": f"Answer D{index}",
        },
        "correct_answer": "ABCD"[index % 4],
        "difficulty": ("easy", "medium", "hard")[index % 3],
    }


def make_data(count=5):
    return {"questions": [make_question(index) for index in range(count)]}


def write_json(tmp_path, data, name="questions.json"):
    path = tmp_path / name
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def expect_error(tmp_path, data, match):
    with pytest.raises(QuestionDataError, match=match):
        load_questions(write_json(tmp_path, data))


# --------------------------------------------------------------------- success


def test_valid_file_is_loaded_unchanged(tmp_path):
    """Title: A valid five-question file loads exactly as written.

    Situation: A temporary JSON file holds five well-formed questions.
    Coverage: STATEMENT, BRANCH, MCDC
    Detail:
    - Runs the whole success path through every validation step.
    - MC/DC: all conditions of every compound validation decision are False,
      i.e. the 'all valid' vector that anchors every independence pair.
    Expected: The returned list equals the file content.
    """
    data = make_data()

    assert load_questions(write_json(tmp_path, data)) == data["questions"]


def test_string_paths_and_path_objects_are_both_accepted(tmp_path):
    """Title: The loader accepts str and pathlib.Path arguments.

    Situation: The same file is loaded once via str and once via Path.
    Coverage: EQUIVALENCE
    Detail:
    - Equivalence class: any path-like argument; callers pass either type.
    Expected: Both calls return identical lists.
    """
    path = write_json(tmp_path, make_data())

    assert load_questions(str(path)) == load_questions(path)


def test_option_order_in_the_file_is_normalised_to_a_through_d(tmp_path):
    """Title: Options listed in a different order come back as A, B, C, D.

    Situation: The file stores option keys in the order D, B, C, A.
    Coverage: EQUIVALENCE
    Detail:
    - Display code iterates labels in order, so the loader must not leak the
      file's key order. Label-to-text mapping must stay intact.
    Expected: Keys are ordered A-D and every label still maps to its text.
    """
    data = make_data()
    original = data["questions"][0]["options"]
    data["questions"][0]["options"] = {k: original[k] for k in "DBCA"}

    loaded = load_questions(write_json(tmp_path, data))

    assert list(loaded[0]["options"]) == ["A", "B", "C", "D"]
    assert loaded[0]["options"] == original


def test_unknown_extra_fields_are_dropped(tmp_path):
    """Title: Fields outside the schema are not passed through.

    Situation: A question carries an extra 'topic' and 'note' field.
    Coverage: EQUIVALENCE
    Detail:
    - The shared bank adds a 'topic' field for Stage Four; Stage Three must
      accept such files and return only its four documented fields.
    Expected: Loading succeeds and the extra keys are absent.
    """
    data = make_data()
    data["questions"][0]["topic"] = "testing"
    data["questions"][0]["note"] = "ignored"

    loaded = load_questions(write_json(tmp_path, data))

    assert set(loaded[0]) == {"question", "options", "correct_answer", "difficulty"}


def test_shared_question_bank_is_valid_for_stage_three():
    """Title: The repository's real quiz_questions.json passes Stage Three.

    Situation: The shared bank used by the game is loaded from disk.
    Coverage: INTEGRATION, EQUIVALENCE
    Detail:
    - Regression guard for edits of the shared bank (Stages Two and Four use
      it too).
    Expected: At least five questions load and all have unique prompts.
    """
    questions = load_questions(QUESTION_FILE)

    assert len(questions) >= 5
    assert len({question["question"] for question in questions}) == len(questions)


# --------------------------------------------------------- file and JSON level


def test_missing_file_is_reported_with_its_path(tmp_path):
    """Title: A missing file raises a clear error.

    Situation: The path points to a file that does not exist.
    Coverage: BRANCH, STATEMENT
    Detail:
    - Takes the OSError exception branch of the file-reading block.
    Expected: QuestionDataError 'Unable to read question file' naming the path.
    """
    with pytest.raises(QuestionDataError, match="Unable to read question file.*missing.json"):
        load_questions(tmp_path / "missing.json")


def test_directory_instead_of_file_is_an_unreadable_file(tmp_path):
    """Title: A directory path is reported as an unreadable file.

    Situation: The path exists but is a directory.
    Coverage: EQUIVALENCE, BRANCH
    Detail:
    - A second operating-system failure class that must map to the same
      QuestionDataError rather than leak IsADirectoryError.
    Expected: QuestionDataError 'Unable to read question file'.
    """
    with pytest.raises(QuestionDataError, match="Unable to read question file"):
        load_questions(tmp_path)


def test_invalid_utf8_is_reported(tmp_path):
    """Title: A file that is not valid UTF-8 is rejected.

    Situation: The file starts with the bytes 0xFF 0xFE.
    Coverage: BRANCH, STATEMENT
    Detail:
    - Takes the UnicodeError exception branch.
    Expected: QuestionDataError 'not valid UTF-8'.
    """
    path = tmp_path / "questions.json"
    path.write_bytes(b"\xff\xfe\x00bad")

    with pytest.raises(QuestionDataError, match="not valid UTF-8"):
        load_questions(path)


@pytest.mark.parametrize(
    "content",
    ['{"questions": [', "", "not json", '\ufeff{"questions": []}'],
    ids=["truncated", "empty-file", "plain-text", "byte-order-mark"],
)
def test_invalid_json_syntax_is_reported_with_position(tmp_path, content):
    """Title: Malformed JSON reports line and column.

    Situation: Truncated JSON, an empty file, plain text, and JSON with a
    byte-order mark.
    Coverage: BRANCH, EQUIVALENCE, BOUNDARY
    Detail:
    - Takes the JSONDecodeError branch. The empty file is the lower boundary
      of file content.
    Expected: QuestionDataError 'Invalid JSON ... line N, column M'.
    """
    path = tmp_path / "questions.json"
    path.write_text(content, encoding="utf-8")

    with pytest.raises(QuestionDataError, match=r"Invalid JSON.*line \d+, column \d+"):
        load_questions(path)


@pytest.mark.parametrize("root", [[], "text", 7, None, True], ids=["list", "str", "int", "null", "bool"])
def test_root_must_be_an_object(tmp_path, root):
    """Title: The JSON root must be an object.

    Situation: The root value is an array, string, number, null, or boolean.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of the 'root is not a dict' check.
    Expected: QuestionDataError 'root must be a JSON object'.
    """
    expect_error(tmp_path, root, "root must be a JSON object")


@pytest.mark.parametrize(
    "data",
    [{}, {"questions": None}, {"questions": "x"}, {"questions": {}}, {"other": []}],
    ids=["no-key", "null", "string", "object", "wrong-key"],
)
def test_questions_must_be_an_array(tmp_path, data):
    """Title: The 'questions' member must be an array.

    Situation: The member is missing, null, a string, or an object.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of the 'questions is not a list' check.
    Expected: QuestionDataError "'questions' must be a JSON array".
    """
    expect_error(tmp_path, data, "must be a JSON array")


@pytest.mark.parametrize(
    ("count", "accepted"),
    [(0, False), (1, False), (4, False), (5, True), (6, True), (146, True)],
)
def test_minimum_question_count_boundary(tmp_path, count, accepted):
    """Title: At least five questions are required (4 fails, 5 passes).

    Situation: Files with 0, 1, 4, 5, 6, and 146 questions.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary values around the limit 5: just below (4), on (5), just above
      (6), plus the empty and large cases.
    Expected: Fewer than five raise 'at least 5 questions'; five or more load.
    """
    path = write_json(tmp_path, make_data(count))

    if accepted:
        assert len(load_questions(path)) == count
    else:
        with pytest.raises(QuestionDataError, match="at least 5 questions"):
            load_questions(path)


# ------------------------------------------------------------ question records


@pytest.mark.parametrize("bad", ["malformed", 5, None, [], True])
@pytest.mark.parametrize("position", [0, 4], ids=["first", "last"])
def test_non_object_question_is_rejected_not_skipped(tmp_path, bad, position):
    """Title: A question that is not an object stops loading.

    Situation: The first or last array item is a string, number, null, list,
    or boolean while the others are valid.
    Coverage: BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Boundary: first and last index of the list. The brief forbids silently
      skipping malformed questions.
    Expected: QuestionDataError naming questions[index] and 'JSON object'.
    """
    data = make_data()
    data["questions"][position] = bad

    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")


@pytest.mark.parametrize(
    "missing",
    [("question",), ("options",), ("correct_answer",), ("difficulty",),
     ("question", "options"), ("question", "options", "correct_answer", "difficulty")],
    ids=lambda fields: "+".join(fields),
)
def test_each_missing_required_field_is_named(tmp_path, missing):
    """Title: Missing required fields are rejected and listed by name.

    Situation: One, two, or all four required fields are absent.
    Coverage: BRANCH, EQUIVALENCE, BOUNDARY
    Detail:
    - Boundary: one missing field and all fields missing.
    Expected: Error names questions[2] and every missing field.
    """
    data = make_data()
    for field in missing:
        del data["questions"][2][field]

    with pytest.raises(QuestionDataError) as error:
        load_questions(write_json(tmp_path, data))

    assert "questions[2]" in str(error.value)
    assert all(field in str(error.value) for field in missing)


@pytest.mark.parametrize(
    "text",
    [
        pytest.param(None, id="type-null"),
        pytest.param(42, id="type-int"),
        pytest.param(["Q"], id="type-list"),
        pytest.param("", id="content-empty"),
        pytest.param("   ", id="content-spaces"),
        pytest.param("\t\n", id="content-whitespace"),
    ],
)
def test_question_text_must_be_a_non_empty_string(tmp_path, text):
    """Title: Question text must be a string with visible characters.

    Situation: The text is null, a number, a list, empty, or only whitespace.
    Coverage: MCDC, BRANCH, EQUIVALENCE, BOUNDARY
    Detail:
    - Decision: 'not isinstance(text, str) or not text.strip()'.
    - MC/DC: type-* cases make condition 1 True (condition 2 short-circuits);
      content-* cases keep condition 1 False and make condition 2 True; the
      valid-file test supplies the all-False vector. Each flips the outcome.
    - Boundary: the empty string and the whitespace-only string.
    Expected: QuestionDataError 'question must be a non-empty string'.
    """
    data = make_data()
    data["questions"][1]["question"] = text

    expect_error(tmp_path, data, r"questions\[1\]\.question must be a non-empty string")


@pytest.mark.parametrize(
    "options",
    [
        pytest.param(None, id="type-null"),
        pytest.param([], id="type-list"),
        pytest.param("ABCD", id="type-string"),
        pytest.param({}, id="labels-empty"),
        pytest.param({"A": "a", "B": "b", "C": "c"}, id="labels-three"),
        pytest.param({"A": "a", "B": "b", "C": "c", "D": "d", "E": "e"}, id="labels-five"),
        pytest.param({"A": "a", "B": "b", "C": "c", "E": "e"}, id="labels-wrong"),
        pytest.param({"a": "a", "b": "b", "c": "c", "d": "d"}, id="labels-lowercase"),
    ],
)
def test_options_must_be_exactly_the_labels_a_to_d(tmp_path, options):
    """Title: Options must be an object with exactly the labels A, B, C, D.

    Situation: Options are null/list/string, empty, three, five, wrongly
    named, or lowercase labels.
    Coverage: MCDC, BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Decision: 'not isinstance(options, dict) or set(options) != labels'.
    - MC/DC: type-* flips condition 1; labels-* keep it False and flip
      condition 2; the valid file is the all-False vector.
    - Boundary: three labels (one too few) and five (one too many).
    Expected: QuestionDataError 'options must contain exactly the labels'.
    """
    data = make_data()
    data["questions"][0]["options"] = options

    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")


@pytest.mark.parametrize(
    "value",
    [
        pytest.param(None, id="type-null"),
        pytest.param(5, id="type-int"),
        pytest.param(["x"], id="type-list"),
        pytest.param("", id="content-empty"),
        pytest.param(" ", id="content-space"),
    ],
)
@pytest.mark.parametrize("label", ["A", "D"], ids=["first-label", "last-label"])
def test_each_option_text_must_be_a_non_empty_string(tmp_path, label, value):
    """Title: Every option text must be a non-empty string.

    Situation: The text of the first or last option is null, a number, a
    list, empty, or a single space.
    Coverage: MCDC, BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Decision inside the any(...) generator: 'not isinstance(text, str) or
      not text.strip()'; type-* flip condition 1, content-* flip condition 2.
    - Boundary: first and last label, so the loop's first and last iteration.
    Expected: QuestionDataError 'options values must be non-empty strings'.
    """
    data = make_data()
    data["questions"][3]["options"][label] = value

    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")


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
    """Title: correct_answer must be exactly one of the labels A-D.

    Situation: The value is null/number/list, empty, lowercase, just outside
    the range ('@' below A, 'E' above D), two letters, or padded.
    Coverage: MCDC, BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Decision: 'not isinstance(value, str) or value not in labels'.
    - MC/DC: type-* flip condition 1; label-* flip condition 2.
    - Boundary: the characters adjacent to the valid range.
    Expected: QuestionDataError 'correct_answer must be one of A, B, C, or D'.
    """
    data = make_data()
    data["questions"][0]["correct_answer"] = answer

    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")


@pytest.mark.parametrize(
    "difficulty",
    [
        pytest.param(None, id="type-null"),
        pytest.param(2, id="type-int"),
        pytest.param(["easy"], id="type-list"),
        pytest.param("", id="value-empty"),
        pytest.param("trivial", id="value-unknown"),
        pytest.param("EASY", id="value-uppercase"),
        pytest.param(" easy", id="value-padded"),
    ],
)
def test_difficulty_must_be_easy_medium_or_hard(tmp_path, difficulty):
    """Title: difficulty must be exactly easy, medium, or hard.

    Situation: The value is null/number/list, empty, unknown, uppercase, or
    padded.
    Coverage: MCDC, BRANCH, EQUIVALENCE
    Detail:
    - Decision: 'not isinstance(value, str) or value not in supported'.
    - MC/DC: type-* flip condition 1; value-* flip condition 2.
    Expected: QuestionDataError 'difficulty must be easy, medium, or hard'.
    """
    data = make_data()
    data["questions"][4]["difficulty"] = difficulty

    expect_error(tmp_path, data, r"questions\[4\]\.difficulty must be easy, medium, or hard")


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
@pytest.mark.parametrize("answer", ["A", "B", "C", "D"])
def test_every_supported_difficulty_and_label_is_accepted(tmp_path, difficulty, answer):
    """Title: All 12 valid difficulty/label combinations load.

    Situation: One question for each difficulty with each correct label.
    Coverage: EQUIVALENCE, BOUNDARY
    Detail:
    - Boundaries of the allowed sets: first and last label, all three levels.
    Expected: The question is returned with the same difficulty and label.
    """
    data = make_data()
    data["questions"][0]["difficulty"] = difficulty
    data["questions"][0]["correct_answer"] = answer

    loaded = load_questions(write_json(tmp_path, data))

    assert (loaded[0]["difficulty"], loaded[0]["correct_answer"]) == (difficulty, answer)


def test_first_invalid_question_is_reported_by_index(tmp_path):
    """Title: Errors name the offending question index.

    Situation: Questions 1 and 3 are invalid; question 1 comes first.
    Coverage: STATEMENT, BRANCH
    Detail:
    - Validation stops at the first failure, with a precise location, so the
      author can fix the file one problem at a time.
    Expected: Error mentions questions[1] and not questions[3].
    """
    data = make_data()
    data["questions"][1]["difficulty"] = "bad"
    data["questions"][3]["difficulty"] = "bad"

    with pytest.raises(QuestionDataError) as error:
        load_questions(write_json(tmp_path, data))

    assert "questions[1]" in str(error.value)
    assert "questions[3]" not in str(error.value)


def test_loader_does_not_modify_its_input_file(tmp_path):
    """Title: Loading never rewrites the question file.

    Situation: A file is loaded and its bytes compared afterwards.
    Coverage: EQUIVALENCE
    Detail:
    - Tests rely on temporary files; the loader must be read-only.
    Expected: File content is byte-identical after loading.
    """
    path = write_json(tmp_path, make_data())
    before = path.read_bytes()

    load_questions(path)

    assert path.read_bytes() == before


def test_loaded_questions_are_independent_copies_of_the_options(tmp_path):
    """Title: Mutating a loaded question does not affect a second load.

    Situation: The returned options dict is changed, then the file is loaded
    again.
    Coverage: EQUIVALENCE
    Detail:
    - Guards against caching of shared mutable state between loads.
    Expected: The second load returns the original option text.
    """
    path = write_json(tmp_path, copy.deepcopy(make_data()))
    first = load_questions(path)
    first[0]["options"]["A"] = "changed"

    assert load_questions(path)[0]["options"]["A"] == "Answer A0"
