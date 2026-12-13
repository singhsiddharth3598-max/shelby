
from app.memory.memory_repository import (
    create_memory,
    get_suggestions,
)
from app.services.debate import run_debate


def test_debate_uses_relevant_approved_memories():
    create_memory(
        "User is a Flutter developer.",
        "professional",
    )

    response = run_debate(
        "Help me plan a Flutter development project."
    )

    assert "User is a Flutter developer." in response.original
    assert "User is a Flutter developer." in response.shadow


def test_debate_does_not_include_unrelated_memories():
    create_memory(
        "User enjoys collecting model cars.",
        "hobby",
    )

    response = run_debate(
        "Help me understand database indexing."
    )

    assert "User enjoys collecting model cars." not in response.original
    assert "User enjoys collecting model cars." not in response.shadow


def test_debate_creates_pending_memory_suggestion():
    response = run_debate(
        "I prefer concise technical explanations."
    )

    suggestions = get_suggestions("pending")

    matching = [
        item for item in suggestions
        if item["conversation_id"] == response.conversation_id
    ]

    assert len(matching) == 1
    assert matching[0]["status"] == "pending"
    assert matching[0]["suggestion_type"] == "new"


def test_debate_does_not_automatically_save_suggestions_as_memories():
    response = run_debate(
        "My goal is to become a solution architect."
    )

    suggestions = get_suggestions("pending")

    matching = [
        item for item in suggestions
        if item["conversation_id"] == response.conversation_id
    ]

    assert len(matching) == 1
    assert matching[0]["status"] == "pending"


def test_debate_still_returns_existing_response_structure():
    response = run_debate("Help me evaluate a business opportunity.")

    assert response.conversation_id is not None
    assert response.idea == "Help me evaluate a business opportunity."
    assert response.original
    assert response.shadow
    assert response.synthesis
    assert response.mode == "offline-rule-based"
