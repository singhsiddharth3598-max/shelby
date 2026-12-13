
from app.personas.original import respond


def test_original_works_without_memory_context():
    result = respond("I have a business meeting tomorrow.")

    assert "OBSERVATIONAL ASSESSMENT" in result
    assert "What stands out:" in result


def test_original_includes_approved_memory_context():
    memories = [
        {
            "content": "User is a Flutter developer.",
            "category": "professional",
        }
    ]

    result = respond(
        "I am planning a technical project.",
        memory_context=memories,
    )

    assert "RELEVANT APPROVED CONTEXT" in result
    assert "User is a Flutter developer." in result


def test_original_works_with_empty_memory_context():
    result = respond("Help me evaluate this situation.", [])

    assert "RELEVANT APPROVED CONTEXT" not in result


def test_original_includes_multiple_memories():
    memories = [
        {"content": "User is a Flutter developer.", "category": "professional"},
        {"content": "User prefers concise explanations.", "category": "preference"},
    ]

    result = respond("Help me plan my next project.", memories)

    assert "User is a Flutter developer." in result
    assert "User prefers concise explanations." in result
