
import re


MEMORY_PATTERNS = [
    (
        "preference",
        re.compile(
            r"\bI prefer\s+(.+?)(?:[.!?]|$)",
            re.IGNORECASE,
        ),
        "User prefers {value}.",
    ),
    (
        "goal",
        re.compile(
            r"\bMy goal is to\s+(.+?)(?:[.!?]|$)",
            re.IGNORECASE,
        ),
        "User's goal is to {value}.",
    ),
    (
        "project",
        re.compile(
            r"\bI'm building\s+(.+?)(?:[.!?]|$)",
            re.IGNORECASE,
        ),
        "User is building {value}.",
    ),
    (
        "professional",
        re.compile(
            r"\bI'm a[n]?\s+(.+?)(?:[.!?]|$)",
            re.IGNORECASE,
        ),
        "User is a {value}.",
    ),
    (
        "instruction",
        re.compile(
            r"\bAlways address me as\s+(.+?)(?:[.!?]|$)",
            re.IGNORECASE,
        ),
        "Always address the user as {value}.",
    ),
]


def analyze_message(message: str) -> list[dict]:
    """
    Identify potential memories from an individual message.

    This function only generates candidates.
    It never saves or approves memories.
    """
    if not isinstance(message, str) or not message.strip():
        return []

    candidates = []
    seen = set()

    for category, pattern, template in MEMORY_PATTERNS:
        matches = pattern.findall(message)

        for match in matches:
            value = match.strip()

            if not value:
                continue

            content = template.format(value=value)
            deduplication_key = (category, content.lower())

            if deduplication_key in seen:
                continue

            seen.add(deduplication_key)

            candidates.append({
                "content": content,
                "category": category,
            })

    return candidates
