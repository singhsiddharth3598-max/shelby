from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["mode"] == "offline-rule-based"


def test_debate_endpoint():
    response = client.post(
        "/debate",
        json={"idea": "I want to start a medical tourism business."},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["conversation_id"] > 0
    assert body["original"]
    assert body["shadow"]
    assert body["synthesis"]


def test_empty_idea_is_rejected():
    response = client.post("/debate", json={"idea": ""})
    assert response.status_code == 422
