
def respond(
    idea: str,
    original_response: str,
    memory_context: list[dict] | None = None,
) -> str:
    """
    Shadow: Shelby's strategic intelligence.

    Uses relevant approved memories as additional context.
    Challenges Original's observations and develops strategy.
    """

    lowered = idea.strip().lower()
    original_lowered = original_response.lower()

    strategic_focus = [
        "Establish the objective before making your move.",
        "Identify the resources, relationships and options available.",
        "Understand what leverage you have and what leverage the other party holds.",
        "Consider the immediate consequences and the next two moves.",
    ]

    if any(term in lowered for term in (
        "business", "startup", "company", "revenue", "investment", "market"
    )):
        strategic_focus = [
            "Identify where the commercial opportunity actually exists.",
            "Determine what customers are willing to pay for.",
            "Find a competitive advantage that is difficult to replicate.",
            "Test the opportunity before committing substantial resources.",
        ]

    elif any(term in lowered for term in (
        "client", "customer", "negotiation", "meeting", "sales", "deal"
    )):
        strategic_focus = [
            "Understand the other party's priorities before presenting your position.",
            "Know your alternatives and your acceptable limits.",
            "Never negotiate without understanding what you are willing to walk away from.",
            "Make the next move deliberately rather than reacting emotionally.",
        ]

    elif any(term in lowered for term in (
        "friend", "dating", "girl", "woman", "relationship",
        "attraction", "flirting", "conversation"
    )):
        strategic_focus = [
            "Be composed, confident and genuinely interested in the other person.",
            "Use wit and thoughtful conversation rather than forced impression management.",
            "Pay attention to reciprocity and respect personal boundaries.",
            "Never mistake persistence for mutual interest.",
        ]

    elif any(term in lowered for term in (
        "crisis", "emergency", "threat", "conflict", "pressure", "danger"
    )):
        strategic_focus = [
            "Stabilize the situation and prioritize immediate safety.",
            "Separate urgent facts from assumptions and distractions.",
            "Identify available options, constraints and potential consequences.",
            "Choose the safest effective move and prepare a contingency.",
        ]

    challenges = []

    if "missing" in original_lowered or "unknown" in original_lowered:
        challenges.append(
            "Original has identified information gaps. Do not fill them "
            "with guesses. Find the fastest reliable way to obtain the missing evidence."
        )

    if "risk" in original_lowered or "caution" in original_lowered:
        challenges.append(
            "Original is right to examine the risks. But risk assessment "
            "must lead to a decision, not become an excuse for permanent hesitation."
        )

    if "inconsisten" in original_lowered or "incentive" in original_lowered:
        challenges.append(
            "The incentives and inconsistencies deserve attention. "
            "Use them to shape the strategy, but verify them before acting."
        )

    if not challenges:
        challenges.append(
            "Observation is useful. The next step is turning those observations "
            "into a deliberate strategy."
        )

    response_sections = [
        "STRATEGIC ASSESSMENT",
        "",
    ]

    if memory_context:
        response_sections.extend([
            "RELEVANT APPROVED CONTEXT",
            *[
                f"- {memory['content']}"
                for memory in memory_context
            ],
            "Use this context to inform strategy, but verify its relevance "
            "before relying on it.",
            "",
        ])

    response_sections.extend([
        "The position:",
        *[f"- {item}" for item in strategic_focus],
        "",
        "Challenge to Original:",
        *[f"- {item}" for item in challenges],
        "",
        "My recommendation:",
        "Stay composed. Understand the leverage. Make a calculated move, "
        "and always know what your next move will be.",
        "",
        "Confidence is valuable. Preparation makes it credible.",
    ])

    return "\n".join(response_sections)
