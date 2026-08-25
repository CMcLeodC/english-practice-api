from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_documentation_location() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "English Practice API",
        "documentation": "/docs",
    }


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "English Practice API",
    }