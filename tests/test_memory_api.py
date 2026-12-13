
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.memory.memory_repository import (
    create_memory,
    create_suggestion,
)
from app.memory.memory_suggestion_manager import (
    approve_suggestion,
)


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


# ---------------- MEMORY UPDATE TESTS ----------------

def test_update_memory_content(client):
    memory = create_memory(
        "User prefers Python.",
        "preference",
    )

    response = client.patch(
        f"/memory/{memory['id']}",
        json={"content": "User prefers Python and FastAPI."},
    )

    assert response.status_code == 200
    assert response.json()["content"] == (
        "User prefers Python and FastAPI."
    )
    assert response.json()["category"] == "preference"


def test_update_memory_category(client):
    memory = create_memory(
        "User is a developer.",
        "professional",
    )

    response = client.patch(
        f"/memory/{memory['id']}",
        json={"category": "career"},
    )

    assert response.status_code == 200
    assert response.json()["category"] == "career"
    assert response.json()["content"] == "User is a developer."


def test_update_memory_content_and_category(client):
    memory = create_memory(
        "Old content.",
        "general",
    )

    response = client.patch(
        f"/memory/{memory['id']}",
        json={
            "content": "Updated content.",
            "category": "preference",
        },
    )

    assert response.status_code == 200
    assert response.json()["content"] == "Updated content."
    assert response.json()["category"] == "preference"


def test_update_memory_without_fields(client):
    memory = create_memory(
        "Existing memory.",
        "general",
    )

    response = client.patch(
        f"/memory/{memory['id']}",
        json={},
    )

    assert response.status_code == 422


def test_update_nonexistent_memory(client):
    response = client.patch(
        "/memory/99999",
        json={"content": "Updated content."},
    )

    assert response.status_code == 404


def test_update_archived_memory(client):
    memory = create_memory(
        "Archived memory.",
        "general",
    )

    client.delete(f"/memory/{memory['id']}")

    response = client.patch(
        f"/memory/{memory['id']}",
        json={"content": "New content."},
    )

    assert response.status_code == 409


def test_update_memory_with_blank_content(client):
    memory = create_memory(
        "Existing memory.",
        "general",
    )

    response = client.patch(
        f"/memory/{memory['id']}",
        json={"content": "   "},
    )

    assert response.status_code == 400


# ---------------- MEMORY ARCHIVAL TESTS ----------------

def test_archive_memory(client):
    memory = create_memory(
        "Memory to archive.",
        "general",
    )

    response = client.delete(
        f"/memory/{memory['id']}"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "archived"

    archived_response = client.get(
        "/memory?memory_status=archived"
    )

    archived_ids = [
        item["id"] for item in archived_response.json()
    ]

    assert memory["id"] in archived_ids


def test_archive_nonexistent_memory(client):
    response = client.delete("/memory/99999")

    assert response.status_code == 404


def test_archive_already_archived_memory(client):
    memory = create_memory(
        "Memory to archive.",
        "general",
    )

    first_response = client.delete(
        f"/memory/{memory['id']}"
    )

    second_response = client.delete(
        f"/memory/{memory['id']}"
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 404


# ---------------- SUGGESTION REJECTION TESTS ----------------

def test_reject_pending_suggestion(client):
    suggestion = create_suggestion(
        content="User prefers Python.",
        category="preference",
    )

    response = client.post(
        f"/memory/suggestions/{suggestion['id']}/reject"
    )

    assert response.status_code == 200
    assert response.json()["status"] == "rejected"


def test_reject_already_processed_suggestion(client):
    suggestion = create_suggestion(
        content="User prefers Python.",
        category="preference",
    )

    approve_suggestion(suggestion["id"])

    response = client.post(
        f"/memory/suggestions/{suggestion['id']}/reject"
    )

    assert response.status_code == 404


def test_reject_nonexistent_suggestion(client):
    response = client.post(
        "/memory/suggestions/99999/reject"
    )

    assert response.status_code == 404
