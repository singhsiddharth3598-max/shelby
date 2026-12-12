from app.services.synthesis import synthesize


def test_synthesis_contains_actionable_steps():
    result = synthesize("careful analysis", "take action")
    assert "Recommended next move" in result
    assert "validation experiment" in result
