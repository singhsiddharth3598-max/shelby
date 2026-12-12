
from app.personas.original import respond as original_respond
from app.personas.shadow import respond as shadow_respond


def test_personas_return_different_perspectives():
    idea = "I want to start a business."

    original = original_respond(idea)
    shadow = shadow_respond(idea, original)

    # Original focuses on observation and analysis.
    assert "observational assessment" in original.lower()
    assert "assumptions" in original.lower()
    assert "evidence" in original.lower()

    # Shadow focuses on strategy and calculated action.
    assert "strategic assessment" in shadow.lower()
    assert "recommendation" in shadow.lower()
    assert "move" in shadow.lower()

    # Both personas must provide distinct perspectives.
    assert original != shadow


def test_shadow_challenges_original_observations():
    idea = "I want to start a business."

    original = original_respond(idea)
    shadow = shadow_respond(idea, original)

    assert "challenge to original" in shadow.lower()
    assert "missing evidence" in shadow.lower()