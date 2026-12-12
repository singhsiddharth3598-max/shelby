
from app.personas.conversational_intelligence import (
    BANTER,
    detect_context,
    get_banter,
)


def test_professional_context_returns_professional_banter():
    result = get_banter("I have a meeting with a potential client.")

    assert result in BANTER["professional"]


def test_social_context_returns_social_banter():
    result = get_banter("I need advice about dating.")

    assert result in BANTER["social"]


def test_technical_context_returns_technical_banter():
    result = get_banter("I am debugging a Python application.")

    assert result in BANTER["technical"]


def test_serious_context_suppresses_banter():
    result = get_banter("There has been a medical emergency.")

    assert result is None


def test_context_detection():
    assert detect_context("I have a business meeting.") == "professional"
    assert detect_context("I need dating advice.") == "social"
    assert detect_context("I have a Python error.") == "technical"
    assert detect_context("There has been an accident.") == "serious"
