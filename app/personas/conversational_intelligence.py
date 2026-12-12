
"""
Shelby's Conversational Intelligence Engine.

Provides adaptive banter using a blend of dry wit,
playful teasing, and context-aware humor.

Stage 1 implementation:
- Fully offline.
- Deterministic and rule-based.
- No external AI or internet calls.
"""

import random


# Situations where humor should be suppressed.
SERIOUS_CONTEXTS = (
    "emergency",
    "accident",
    "suicide",
    "self harm",
    "death",
    "grief",
    "abuse",
    "violence",
    "medical emergency",
    "life threatening",
    "danger",
)

SOCIAL_CONTEXTS = (
    "dating",
    "girl",
    "woman",
    "friend",
    "relationship",
    "flirting",
    "attraction",
    "conversation",
    "crush",
)

PROFESSIONAL_CONTEXTS = (
    "client",
    "customer",
    "business",
    "startup",
    "company",
    "meeting",
    "negotiation",
    "sales",
    "deal",
    "interview",
)

TECHNICAL_CONTEXTS = (
    "python",
    "flutter",
    "react",
    "javascript",
    "typescript",
    "database",
    "api",
    "debug",
    "coding",
    "programming",
    "error",
    "git",
)


BANTER = {
    "casual": [
        "Well, that is certainly one way to approach it. Not necessarily the sensible one, but one nonetheless.",
        "Interesting. I see we're keeping things unpredictable.",
        "I would question your judgment, but I suspect that's precisely what you're expecting.",
    ],
    "social": [
        "First rule: stop treating a normal conversation like a military operation.",
        "A little confidence goes a long way. Desperation, on the other hand, travels remarkably fast.",
        "Be interesting, be genuine, and for heaven's sake, let the other person speak.",
    ],
    "professional": [
        "Let's make sure we're negotiating from a position of knowledge rather than enthusiasm.",
        "A promising opportunity. Now let's establish whether the numbers agree.",
        "Charm opens doors. Preparation prevents them from closing.",
    ],
    "technical": [
        "Another technical adventure. At least this one has a stack trace.",
        "Let's not declare war on the entire codebase just yet.",
        "One problem at a time. Software has a rather unfortunate habit of remembering every shortcut.",
    ],
}


def detect_context(idea: str) -> str:
    """Identify the broad conversational context."""

    lowered = idea.lower()

    if any(term in lowered for term in SERIOUS_CONTEXTS):
        return "serious"

    if any(term in lowered for term in SOCIAL_CONTEXTS):
        return "social"

    if any(term in lowered for term in PROFESSIONAL_CONTEXTS):
        return "professional"

    if any(term in lowered for term in TECHNICAL_CONTEXTS):
        return "technical"

    return "casual"


def get_banter(idea: str) -> str | None:
    """
    Return a context-aware banter line.

    Returns None when humor is inappropriate.

    Humor selection is deterministic in policy but randomly
    selects among available lines in this prototype.
    """

    context = detect_context(idea)

    if context == "serious":
        return None

    available_lines = BANTER.get(context, BANTER["casual"])

    return random.choice(available_lines)