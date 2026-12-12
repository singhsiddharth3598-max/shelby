
from app.services.synthesis import synthesize


def test_synthesis_contains_actionable_steps():
    result = synthesize("careful analysis", "take action")

    assert "Recommended next steps" in result
    assert "Define the outcome" in result
    assert "Separate verified facts" in result
    assert "make your next move with purpose" in result


def test_synthesis_uses_professional_context():
    result = synthesize(
        "Assess the client",
        "Prepare a negotiation strategy",
        "I have a meeting with a potential client."
    )

    assert "client's objectives" in result
    assert "negotiation limits" in result


def test_synthesis_uses_social_context():
    result = synthesize(
        "Observe conversational engagement",
        "Be confident",
        "I want to improve my dating conversations."
    )

    assert "genuine curiosity" in result
    assert "reciprocal engagement" in result


def test_synthesis_suppresses_humorous_opening_in_serious_context():
    result = synthesize(
        "Identify immediate risks",
        "Prioritize safety",
        "There has been a medical emergency."
    )

    assert "focus on what matters immediately" in result
    assert "emergency services" in result
