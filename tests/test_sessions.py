from fastapi.testclient import TestClient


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