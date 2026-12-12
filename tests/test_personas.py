from app.personas.original import respond as original_respond
from app.personas.shadow import respond as shadow_respond


def test_personas_return_different_perspectives():
    idea = "I want to start a business."
    original = original_respond(idea)
    shadow = shadow_respond(idea, original)
    assert "carefully" in original.lower()
    assert "pay" in shadow.lower()
    assert original != shadow
