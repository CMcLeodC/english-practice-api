from fastapi.testclient import TestClient


def test_list_question_categories(
    client: TestClient,
) -> None:
    response = client.get("/questions/categories")

    assert response.status_code == 200
    assert response.json() == [
        {
            "category": "Advanced vocabulary",
            "question_count": 3,
        },
        {
            "category": "Grammar",
            "question_count": 3,
        },
        {
            "category": "Idioms",
            "question_count": 3,
        },
        {
            "category": "Phrasal verbs",
            "question_count": 3,
        },
    ]