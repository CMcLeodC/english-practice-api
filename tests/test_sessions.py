from fastapi.testclient import TestClient

from app.question_data import QUESTION_DATA, QuestionSeed


def find_seed_question(prompt: str) -> QuestionSeed:
    return next(
        question
        for question in QUESTION_DATA
        if question["prompt"] == prompt
    )


def test_create_session_returns_first_question_without_answer(
    client: TestClient,
) -> None:
    response = client.post(
        "/sessions",
        json={"question_count": 5},
    )

    assert response.status_code == 201

    response_data = response.json()
    question = response_data["current_question"]

    assert response_data["total_questions"] == 5
    assert response_data["score"] == 0
    assert response_data["question_number"] == 1
    assert len(response_data["session_id"]) == 36
    assert len(question["options"]) == 4

    assert "correct_answer" not in question
    assert "explanation" not in question
    assert "example" not in question


def test_create_session_rejects_unavailable_category_size(
    client: TestClient,
) -> None:
    response = client.post(
        "/sessions",
        json={
            "question_count": 4,
            "category": "Idioms",
        },
    )

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Not enough questions are available for this request."
    }


def test_correct_answer_updates_score_and_completes_session(
    client: TestClient,
) -> None:
    session_response = client.post(
        "/sessions",
        json={"question_count": 1},
    )
    session_data = session_response.json()
    question = session_data["current_question"]
    seed_question = find_seed_question(question["prompt"])

    answer_response = client.post(
        f"/sessions/{session_data['session_id']}/answers",
        json={
            "question_id": question["id"],
            "answer": seed_question["correct_answer"],
        },
    )

    assert answer_response.status_code == 200

    feedback = answer_response.json()

    assert feedback["correct"] is True
    assert feedback["correct_answer"] == seed_question["correct_answer"]
    assert feedback["explanation"] == seed_question["explanation"]
    assert feedback["example"] == seed_question["example"]
    assert feedback["score"] == 1
    assert feedback["answered_questions"] == 1
    assert feedback["total_questions"] == 1
    assert feedback["completed"] is True
    assert feedback["next_question"] is None

    repeated_response = client.post(
        f"/sessions/{session_data['session_id']}/answers",
        json={
            "question_id": question["id"],
            "answer": seed_question["correct_answer"],
        },
    )

    assert repeated_response.status_code == 409
    assert repeated_response.json() == {
        "detail": "This practice session is already complete."
    }


def test_incorrect_answer_keeps_score_and_returns_next_question(
    client: TestClient,
) -> None:
    session_response = client.post(
        "/sessions",
        json={"question_count": 2},
    )
    session_data = session_response.json()
    question = session_data["current_question"]
    seed_question = find_seed_question(question["prompt"])
    incorrect_answer = next(
        option
        for option in question["options"]
        if option != seed_question["correct_answer"]
    )

    answer_response = client.post(
        f"/sessions/{session_data['session_id']}/answers",
        json={
            "question_id": question["id"],
            "answer": incorrect_answer,
        },
    )

    assert answer_response.status_code == 200

    feedback = answer_response.json()

    assert feedback["correct"] is False
    assert feedback["score"] == 0
    assert feedback["answered_questions"] == 1
    assert feedback["completed"] is False
    assert feedback["next_question"] is not None
    assert "correct_answer" not in feedback["next_question"]


def test_submit_answer_rejects_value_outside_available_options(
    client: TestClient,
) -> None:
    session_data = client.post(
        "/sessions",
        json={"question_count": 1},
    ).json()
    question = session_data["current_question"]

    response = client.post(
        f"/sessions/{session_data['session_id']}/answers",
        json={
            "question_id": question["id"],
            "answer": "This is not an available option",
        },
    )

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Answer must be one of the available options."
    }


def test_submit_answer_rejects_wrong_question(
    client: TestClient,
) -> None:
    session_data = client.post(
        "/sessions",
        json={"question_count": 1},
    ).json()
    question = session_data["current_question"]

    response = client.post(
        f"/sessions/{session_data['session_id']}/answers",
        json={
            "question_id": question["id"] + 1000,
            "answer": question["options"][0],
        },
    )

    assert response.status_code == 409
    assert response.json() == {
        "detail": "This is not the current question."
    }


def test_results_include_category_and_missed_question_review(
    client: TestClient,
) -> None:
    session_data = client.post(
        "/sessions",
        json={"question_count": 1},
    ).json()
    question = session_data["current_question"]
    seed_question = find_seed_question(question["prompt"])
    incorrect_answer = next(
        option
        for option in question["options"]
        if option != seed_question["correct_answer"]
    )

    client.post(
        f"/sessions/{session_data['session_id']}/answers",
        json={
            "question_id": question["id"],
            "answer": incorrect_answer,
        },
    )

    response = client.get(
        f"/sessions/{session_data['session_id']}/results"
    )

    assert response.status_code == 200

    results = response.json()

    assert results["completed"] is True
    assert results["score"] == 0
    assert results["total_questions"] == 1
    assert results["percentage"] == 0.0
    assert results["categories"] == [
        {
            "category": question["category"],
            "correct_answers": 0,
            "total_questions": 1,
        }
    ]
    assert results["missed_questions"] == [
        {
            "question_id": question["id"],
            "category": question["category"],
            "prompt": question["prompt"],
            "submitted_answer": incorrect_answer,
            "correct_answer": seed_question["correct_answer"],
            "explanation": seed_question["explanation"],
            "example": seed_question["example"],
        }
    ]


def test_results_reject_incomplete_session(
    client: TestClient,
) -> None:
    session_data = client.post(
        "/sessions",
        json={"question_count": 2},
    ).json()

    response = client.get(
        f"/sessions/{session_data['session_id']}/results"
    )

    assert response.status_code == 409
    assert response.json() == {
        "detail": (
            "Results are available after the session is complete."
        )
    }


def test_results_return_not_found_for_unknown_session(
    client: TestClient,
) -> None:
    response = client.get(
        "/sessions/00000000-0000-0000-0000-000000000000/results"
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Practice session not found."
    }