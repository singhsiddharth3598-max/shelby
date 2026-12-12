
def respond(idea: str) -> str:
    """
    Original: Shelby's observational intelligence.

    Inspired by high-level traits of a perceptive psychological observer.

    Responsibilities:
    - Examine the information provided.
    - Identify clues, assumptions and inconsistencies.
    - Consider human behavior and incentives.
    - Ask questions that reveal missing information.
    - Distinguish evidence from speculation.

    This is a deterministic, rule-based implementation.
    It cannot genuinely read emotions or detect deception.
    """

    text = idea.strip()
    lowered = text.lower()

    observations = [
        "The objective needs to be clearly defined before judging the situation.",
        "Separate what is directly known from what is being assumed.",
        "Look for inconsistencies between stated intentions and available evidence.",
    ]

    questions = [
        "What information is missing from the situation?",
        "What would change our interpretation if it turned out to be true?",
        "What evidence could confirm or disprove the current assumptions?",
    ]

    if any(term in lowered for term in (
        "client", "customer", "negotiation", "meeting", "sales", "deal"
    )):
        observations.append(
            "Pay attention to the other party's incentives, priorities, "
            "objections and decision-making authority."
        )
        questions.append(
            "What does the other party actually want, and what might "
            "prevent them from agreeing?"
        )

    if any(term in lowered for term in (
        "friend", "dating", "girl", "woman", "relationship",
        "attraction", "flirting", "conversation"
    )):
        observations.append(
            "Consider conversational engagement, consistency, boundaries "
            "and reciprocal interest rather than assuming someone's feelings."
        )
        questions.append(
            "Are their actions and words consistent, and is the interest reciprocal?"
        )

    if any(term in lowered for term in (
        "manipulation", "lie", "lying", "deception", "threat", "suspicious"
    )):
        observations.append(
            "Examine verifiable inconsistencies, incentives and alternative "
            "explanations before concluding that someone is being deceptive."
        )
        questions.append(
            "What independent evidence supports the suspicion?"
        )

    if any(term in lowered for term in (
        "business", "startup", "company", "revenue", "investment", "market"
    )):
        observations.append(
            "Identify the people involved, their incentives, the market "
            "assumptions and the evidence supporting demand."
        )
        questions.append(
            "Who benefits from this arrangement, and whose interests might conflict?"
        )

    return "\n".join([
        "OBSERVATIONAL ASSESSMENT",
        "",
        "What stands out:",
        *[f"- {item}" for item in observations],
        "",
        "Questions worth asking:",
        *[f"- {item}" for item in questions],
        "",
        "Assessment:",
        "These are analytical observations based only on the information "
        "provided. They are not proof of hidden intentions or emotions.",
    ])