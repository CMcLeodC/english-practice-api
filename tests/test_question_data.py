from app.question_data import QUESTION_DATA


def test_question_bank_contains_twelve_questions() -> None:
    assert len(QUESTION_DATA) == 12


def test_every_question_has_four_unique_options() -> None:
    for question in QUESTION_DATA:
        options = question["options"]

        assert len(options) == 4
        assert len(set(options)) == 4


def test_correct_answer_appears_once_in_options() -> None:
    for question in QUESTION_DATA:
        assert question["options"].count(question["correct_answer"]) == 1


def test_question_bank_covers_multiple_categories() -> None:
    categories = {question["category"] for question in QUESTION_DATA}

    assert categories == {
        "Idioms",
        "Phrasal verbs",
        "Advanced vocabulary",
        "Grammar",
    }