"""Answer checking: how a typed answer is matched against the correct label.

Unit under test: ``quiz.is_correct_answer``. The function has one type check
and one comparison, so these tests cover every statement and branch, every
valid and invalid input class, and the boundaries of the accepted A-D range.
"""

import pytest

from quiz import is_correct_answer

LABELS = "ABCD"


@pytest.mark.parametrize(
    ("answer", "correct_answer"),
    [(a, c) for a in LABELS for c in LABELS],
    ids=lambda value: str(value),
)
def test_every_label_is_matched_against_every_correct_label(answer, correct_answer):
    """Title: All 16 answer/correct-label pairs are judged correctly.

    Situation: The player types one of the four labels and the question's
    correct label is any of the four labels (full 4 x 4 cross product).
    Coverage: STATEMENT, BRANCH, EQUIVALENCE
    Detail:
    - Executes the comparison statement and its true branch (answer equals the
      correct label) and its false branch (answer differs).
    - Protects against hard-coded or swapped labels such as always accepting B.
    Expected: The answer is correct exactly when both labels are identical.
    """
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)


@pytest.mark.parametrize(
    ("template", "correct_answer"),
    [
        (template, label)
        for label in LABELS
        for template in ("{lower}", " {lower} ", "\t{upper}\n", "  {upper}", "{lower}   ", "\n\n{lower}\r\n")
    ],
    ids=lambda value: repr(value),
)
def test_case_and_surrounding_whitespace_are_ignored(template, correct_answer):
    """Title: Lowercase labels and surrounding whitespace are accepted.

    Situation: The player types the right label in lowercase and/or with
    spaces, tabs, or line breaks around it, as the project brief requires.
    Coverage: EQUIVALENCE, BOUNDARY
    Detail:
    - Equivalence class: every case/whitespace variant of a correct label.
    - Boundary: zero, one, and several whitespace characters on either side.
    Expected: Every variant of the correct label is judged correct.
    """
    answer = template.format(lower=correct_answer.lower(), upper=correct_answer)
    assert is_correct_answer(answer, correct_answer) is True


@pytest.mark.parametrize("correct_answer", LABELS)
@pytest.mark.parametrize(
    "answer",
    ["", " ", "\t\n", "X", "AA", "A B", "A!", "1", "AB", "ab", "a.", "(a)", "ａ", "Ａ", "é"],
    ids=lambda value: repr(value),
)
def test_malformed_text_is_never_correct(answer, correct_answer):
    """Title: Empty, multi-character, punctuation, and look-alike text is wrong.

    Situation: The player presses Enter, types whitespace only, two labels,
    punctuation, digits, or full-width look-alike letters.
    Coverage: EQUIVALENCE, BOUNDARY, BRANCH
    Detail:
    - Equivalence class: strings that are not a single A-D letter after
      trimming. Includes the empty-string and whitespace-only boundaries and
      the length-two boundary just above a valid label.
    - Takes the false branch of the comparison for all four correct labels.
    Expected: The answer is judged incorrect, without raising an exception.
    """
    assert is_correct_answer(answer, correct_answer) is False


@pytest.mark.parametrize("answer", ["@", "E", "`", "e", "Z", "[", "/"])
def test_characters_adjacent_to_the_label_range_are_rejected(answer):
    """Title: Characters just outside A-D (and a-d) are rejected.

    Situation: The player types '@' (just below 'A'), 'E' (just above 'D'),
    '`' (just below 'a'), 'e' (just above 'd'), and other neighbours.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Boundary values of the valid label alphabet in both upper and lower
      case; catches range-based comparisons with an off-by-one error.
    Expected: None of them is correct for any correct label.
    """
    for correct_answer in LABELS:
        assert is_correct_answer(answer, correct_answer) is False


@pytest.mark.parametrize(
    "answer",
    [
        pytest.param(None, id="none"),
        pytest.param(1, id="integer"),
        pytest.param(0, id="zero"),
        pytest.param(1.5, id="float"),
        pytest.param(True, id="boolean"),
        pytest.param([], id="list"),
        pytest.param(["A"], id="list-with-label"),
        pytest.param({}, id="dict"),
        pytest.param(("A",), id="tuple"),
        pytest.param(b"A", id="bytes"),
        pytest.param(object(), id="object"),
    ],
)
def test_non_string_answers_are_incorrect_without_exception(answer):
    """Title: Non-string input values are wrong, never an error.

    Situation: An injected input function returns None, numbers, containers,
    bytes, or an arbitrary object instead of text.
    Coverage: BRANCH, STATEMENT, EQUIVALENCE, MCDC
    Detail:
    - Takes the true branch of the isinstance(answer, str) guard, which
      returns False before any string method (strip/upper) could crash.
    - MC/DC: the decision has one condition, so the str / non-str pair
      (this test versus the label tests) is its independence pair.
    Expected: The result is False and no exception is raised.
    """
    assert is_correct_answer(answer, "A") is False
