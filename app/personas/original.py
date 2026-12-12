def respond(idea: str) -> str:
    """Deterministic placeholder for the calm, analytical persona."""
    lowered = idea.lower()
    points = [
        "Clarify the target customer and the problem being solved.",
        "Validate demand before committing significant time or money.",
        "Map the operational, legal, safety, and financial risks.",
    ]
    if any(word in lowered for word in ("business", "startup", "company", "sell")):
        points.insert(1, "Estimate costs, pricing, margins, and the path to sustainable revenue.")
    return (
        "Let's assess this carefully.\n"
        + "\n".join(f"- {point}" for point in points)
        + "\n\nI don't have enough verified information to judge the specific market or numbers yet."
    )
