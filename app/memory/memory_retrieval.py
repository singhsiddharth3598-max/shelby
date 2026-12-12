
import re

from app.memory.memory_repository import get_memories


STOP_WORDS = {
    "a", "an", "the", "is", "am", "are", "was", "were",
    "i", "me", "my", "we", "our", "you", "your",
    "to", "of", "in", "on", "at", "for", "with",
    "and", "or", "but", "this", "that", "it",
    "what", "how", "when", "where", "why",
}


def _extract_keywords(text: str) -> set[str]:
    words = set(re.findall(r"[a-zA-Z0-9]+", text.lower()))
    return words - STOP_WORDS


def retrieve_relevant_memories(
    query: str,
    limit: int = 5,
) -> list[dict]:
    """
    Retrieve relevant approved memories using keyword overlap.

    Only active persistent memories are considered.
    Results are ordered by relevance, highest first.
    """
    if not isinstance(query, str) or not query.strip():
        return []

    if not isinstance(limit, int) or isinstance(limit, bool) or limit <= 0:
        return []

    query_keywords = _extract_keywords(query)

    if not query_keywords:
        return []

    active_memories = get_memories(status="active")
    relevant_memories = []

    for memory in active_memories:
        memory_keywords = _extract_keywords(memory["content"])
        common_keywords = query_keywords.intersection(memory_keywords)

        if not common_keywords:
            continue

        score = len(common_keywords) / len(query_keywords)

        relevant_memories.append({
            **memory,
            "relevance_score": round(score, 3),
        })

    relevant_memories.sort(
        key=lambda memory: (
            memory["relevance_score"],
            memory["id"],
        ),
        reverse=True,
    )

    return relevant_memories[:limit]
