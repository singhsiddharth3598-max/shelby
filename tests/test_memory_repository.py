
import pytest

from app.memory.memory_repository import (
    create_suggestion,
    get_suggestion,
    get_suggestions,
    update_suggestion_status,
    create_memory,
    get_memory,
    get_memories,
    update_memory,
    archive_memory,
)


def test_create_and_get_memory():
    memory = create_memory(
        content="User prefers concise technical explanations.",
        category="preference",
    )

    retrieved = get_memory(memory["id"])

    assert retrieved is not None
    assert retrieved["content"] == "User prefers concise technical explanations."
    assert retrieved["category"] == "preference"
    assert retrieved["status"] == "active"


def test_get_memories_by_status():
    active = create_memory("Active memory", "general")
    archived = create_memory("Archived memory", "general")

    archive_memory(archived["id"])

    active_memories = get_memories("active")
    archived_memories = get_memories("archived")

    assert any(item["id"] == active["id"] for item in active_memories)
    assert any(item["id"] == archived["id"] for item in archived_memories)


def test_update_memory():
    memory = create_memory("Old preference", "preference")

    updated = update_memory(
        memory["id"],
        "Updated preference",
        "preference",
    )

    assert updated is not None
    assert updated["content"] == "Updated preference"


def test_archive_memory():
    memory = create_memory("Temporary memory", "general")

    result = archive_memory(memory["id"])

    assert result is True
    assert get_memory(memory["id"])["status"] == "archived"


def test_create_new_suggestion():
    suggestion = create_suggestion(
        content="User prefers Python for backend development.",
        category="preference",
    )

    assert suggestion["status"] == "pending"
    assert suggestion["suggestion_type"] == "new"


def test_create_update_suggestion():
    memory = create_memory("Old preference", "preference")

    suggestion = create_suggestion(
        content="Updated preference",
        category="preference",
        suggestion_type="update",
        target_memory_id=memory["id"],
    )

    assert suggestion["suggestion_type"] == "update"
    assert suggestion["target_memory_id"] == memory["id"]


def test_get_suggestions_by_status():
    suggestion = create_suggestion(
        content="User likes strategic discussions.",
        category="preference",
    )

    pending = get_suggestions("pending")

    assert any(item["id"] == suggestion["id"] for item in pending)


def test_reject_suggestion():
    suggestion = create_suggestion(
        content="User prefers short answers.",
        category="preference",
    )

    rejected = update_suggestion_status(suggestion["id"], "rejected")

    assert rejected["status"] == "rejected"


def test_reject_invalid_suggestion_type():
    with pytest.raises(ValueError):
        create_suggestion(
            content="Some memory",
            category="general",
            suggestion_type="invalid",
        )


def test_update_suggestion_requires_target():
    with pytest.raises(ValueError):
        create_suggestion(
            content="Updated memory",
            category="general",
            suggestion_type="update",
        )


def test_reject_empty_memory_content():
    with pytest.raises(ValueError):
        create_memory("   ", "general")


def test_reject_empty_memory_category():
    with pytest.raises(ValueError):
        create_memory("Some content", "   ")


def test_reject_invalid_memory_status():
    with pytest.raises(ValueError):
        get_memories("pending")


def test_reject_invalid_suggestion_status():
    with pytest.raises(ValueError):
        get_suggestions("invalid")
