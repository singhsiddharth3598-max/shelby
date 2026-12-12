def respond(idea: str, original_response: str) -> str:
    """Deterministic placeholder for the assertive challenger persona."""
    lowered = idea.lower()
    if any(term in lowered for term in ("business", "startup", "company", "sell")):
        challenge = (
            "Stop polishing the idea before testing whether anyone will pay. "
            "Speak to ten target customers, ask about their current workaround, "
            "and try to secure concrete pilot interest."
        )
    else:
        challenge = (
            "The idea is still too broad. State the outcome you want, the constraints, "
            "and what evidence would prove the approach works."
        )
    return (
        f"{challenge}\n\n"
        "Challenge to the cautious view: risk analysis is useful, but don't let planning "
        "become an excuse to avoid a small, measurable experiment."
    )
