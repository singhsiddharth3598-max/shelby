
import pytest

from app.memory.memory_repository import (
    create_memory,
    get_memory,
    get_memories,
    get_suggestion,
)
from app.memory.memory_suggestion_manager import (
    suggest_memories,
    approve_suggestion,
    reject_suggestion,
)


def test_new_candidate_creates_pending_suggestion():
    suggestions = suggest_memories([
        {
            "content": "User prefers concise explanations.",
            "category": "preference",
        }
    ])

    assert len(suggestions) == 1
    assert suggestions[0]["suggestion_type"] == "new"
    assert suggestions[0]["status"] == "pending"


def test_duplicate_active_memory_is_not_suggested():
    create_memory("User prefers concise explanations.", "preference")

    suggestions = suggest_memories([
        {
            "content": "User prefers concise explanations.",
            "category": "preference",
        }
    ])

    assert suggestions == []


def test_similar_memory_creates_update_suggestion():
    memory = create_memory(
        "User prefers concise technical explanations.",
        "preference",
    )

    suggestions = suggest_memories([
        {
            "content": "User prefers concise technical answers.",
            "category": "preference",
        }
    ])

    assert len(suggestions) == 1
    assert suggestions[0]["suggestion_type"] == "update"
    assert suggestions[0]["target_memory_id"] == memory["id"]


def test_approve_new_suggestion_creates_memory():
    suggestions = suggest_memories([
        {
            "content": "User is a Flutter developer.",
            "category": "professional",
        }
    ])

    memory = approve_suggestion(suggestions[0]["id"])

    assert memory is not None
    assert memory["content"] == "User is a Flutter developer."
    assert memory["status"] == "active"
    assert get_suggestion(suggestions[0]["id"])["status"] == "approved"


def test_approve_update_archives_old_memory():
    old_memory = create_memory(
        "User prefers concise technical explanations.",
        "preference",
    )

    suggestions = suggest_memories([
        {
            "content": "User prefers concise technical answers.",
            "category": "preference",
        }
    ])

    new_memory = approve_suggestion(suggestions[0]["id"])

    assert get_memory(old_memory["id"])["status"] == "archived"
    assert new_memory["status"] == "active"
    assert new_memory["content"] == "User prefers concise technical answers."


def test_reject_suggestion_does_not_create_memory():
    suggestions = suggest_memories([
        {
            "content": "User wants to become an architect.",
            "category": "goal",
        }
    ])

    suggestion_id = suggestions[0]["id"]
    result = reject_suggestion(suggestion_id)

    assert result["status"] == "rejected"
    assert get_memories("active") == []


def test_cannot_approve_same_suggestion_twice():
    suggestions = suggest_memories([
        {
            "content": "User is a developer.",
            "category": "professional",
        }
    ])

    suggestion_id = suggestions[0]["id"]

    assert approve_suggestion(suggestion_id) is not None
    assert approve_suggestion(suggestion_id) is None


def test_repeated_pending_suggestion_is_not_duplicated():
    candidate = [{
        "content": "User prefers concise explanations.",
        "category": "preference",
    }]

    first = suggest_memories(candidate)
    second = suggest_memories(candidate)

    assert len(first) == 1
    assert second == []


def test_empty_candidates_return_no_suggestions():
    assert suggest_memories([]) == []


def test_update_approval_fails_if_target_is_archived():
    old_memory = create_memory(
        "User prefers concise technical explanations.",
        "preference",
    )

    suggestions = suggest_memories([
        {
            "content": "User prefers concise technical answers.",
            "category": "preference",
        }
    ])

    from app.memory.memory_repository import archive_memory

    archive_memory(old_memory["id"])

    with pytest.raises(ValueError):
        approve_suggestion(suggestions[0]["id"])
