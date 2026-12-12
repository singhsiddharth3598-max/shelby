
"""
Shelby's Synthesis Engine.

Combines Original's observational intelligence and
Shadow's strategic intelligence into one coherent response.

Stage 1:
- Offline and deterministic.
- Context-aware recommendations.
- JARVIS-inspired communication style.
- No external AI or internet calls.
"""


def detect_situation(idea: str) -> str:
    """Identify the primary situation from the user's input."""

    lowered = idea.lower()

    serious_keywords = (
        "emergency", "accident", "suicide", "self harm",
        "death", "grief", "abuse", "violence", "danger",
        "medical emergency", "life threatening",
    )

    social_keywords = (
        "dating", "girl", "woman", "friend", "relationship",
        "attraction", "flirting", "conversation", "crush",
    )

    professional_keywords = (
        "client", "customer", "meeting", "negotiation",
        "sales", "deal", "interview",
    )

    business_keywords = (
        "business", "startup", "company", "revenue",
        "investment", "market",
    )

    technical_keywords = (
        "python", "flutter", "react", "javascript",
        "typescript", "database", "api", "debug",
        "coding", "programming", "error", "git",
    )

    if any(word in lowered for word in serious_keywords):
        return "serious"

    if any(word in lowered for word in social_keywords):
        return "social"

    if any(word in lowered for word in professional_keywords):
        return "professional"

    if any(word in lowered for word in business_keywords):
        return "business"

    if any(word in lowered for word in technical_keywords):
        return "technical"

    return "general"


def build_recommendation(context: str) -> str:
    """Generate a recommendation appropriate to the situation."""

    recommendations = {
        "professional": (
            "1. Establish the client's objectives and expectations.\n"
            "2. Prepare your proposal, supporting evidence and likely responses "
            "to objections.\n"
            "3. Define the outcome you want and your acceptable negotiation limits."
        ),

        "social": (
            "1. Approach the conversation with genuine curiosity and confidence.\n"
            "2. Listen actively and pay attention to reciprocal engagement.\n"
            "3. Let the interaction develop naturally without forcing an outcome."
        ),

        "business": (
            "1. Identify a specific customer problem and target audience.\n"
            "2. Validate demand through conversations and small experiments.\n"
            "3. Evaluate costs, risks and commercial viability before investing heavily."
        ),

        "technical": (
            "1. Reproduce the issue and identify the exact failure point.\n"
            "2. Inspect relevant code, logs and dependencies.\n"
            "3. Implement the smallest reliable fix and verify it with tests."
        ),

        "serious": (
            "1. Prioritize immediate safety and contact local emergency services "
            "when necessary.\n"
            "2. Follow instructions from qualified emergency responders.\n"
            "3. Avoid taking actions that could put anyone at further risk."
        ),

        "general": (
            "1. Define the outcome you want to achieve.\n"
            "2. Separate verified facts from assumptions.\n"
            "3. Choose a practical next step and evaluate the result."
        ),
    }

    return recommendations[context]


def synthesize(original: str, shadow: str, idea: str = "") -> str:
    """
    Combine both perspectives into one coherent recommendation.

    Original contributes observations.
    Shadow contributes strategy.
    Shelby delivers the unified conclusion.
    """

    context = detect_situation(idea)
    recommendation = build_recommendation(context)

    if context == "serious":
        opening = "Understood. Let's focus on what matters immediately."
    elif context == "professional":
        opening = "Certainly. Let's approach this methodically."
    elif context == "social":
        opening = "Of course. Let's approach this with confidence and awareness."
    elif context == "business":
        opening = "An interesting opportunity. Let's examine its commercial potential."
    elif context == "technical":
        opening = "Certainly. Let's isolate the problem and work through it."
    else:
        opening = "Very well. Let's examine the situation."

    return (
        f"{opening}\n\n"
        "My assessment:\n"
        "Original has examined the available information, assumptions "
        "and relevant observations. Shadow has considered the strategic "
        "implications and possible actions.\n\n"
        "Recommended next steps:\n"
        f"{recommendation}\n\n"
        "The conclusion:\n"
        "Proceed deliberately. Verify what matters, remain adaptable, "
        "and make your next move with purpose.\n\n"
        "This is a deterministic, rule-based prototype response."
    )
