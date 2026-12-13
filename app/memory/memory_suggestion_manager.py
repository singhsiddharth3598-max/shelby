
import re
from datetime import datetime, timezone

from app.database.connection import get_connection


STOP_WORDS = {
    "user", "is", "a", "an", "the", "to", "of", "and",
    "as", "always", "prefers", "prefer", "goal", "building",
}


def _timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def _meaningful_words(content: str) -> set[str]:
    words = set(re.findall(r"[a-zA-Z0-9]+", content.lower()))
    return words - STOP_WORDS


def _is_similar(first: str, second: str) -> bool:
    first_words = _meaningful_words(first)
    second_words = _meaningful_words(second)

    if not first_words or not second_words:
        return False

    common_words = first_words.intersection(second_words)

    similarity = len(common_words) / min(
        len(first_words),
        len(second_words),
    )

    return similarity >= 0.5


def suggest_memories(
    candidates: list[dict],
    conversation_id: int | None = None,
) -> list[dict]:
    """
    Convert analyzer candidates into pending suggestions.

    Similar existing memories become update suggestions.
    No persistent memory is created here.
    """
    suggestions = []

    with get_connection() as connection:
        for candidate in candidates:
            content = candidate["content"].strip()
            category = candidate["category"].strip()

            if not content or not category:
                continue

            existing_memories = connection.execute(
                """
                SELECT id, content, category
                FROM persistent_memories
                WHERE status = 'active' AND category = ?
                """,
                (category,),
            ).fetchall()

            # Ignore exact duplicates already stored as active memories.
            if any(
                row["content"].strip().lower() == content.lower()
                for row in existing_memories
            ):
                continue

            # Find a sufficiently similar memory that may need updating.
            matching_memory = next(
                (
                    row for row in existing_memories
                    if _is_similar(row["content"], content)
                ),
                None,
            )

            suggestion_type = "update" if matching_memory else "new"
            target_memory_id = (
                matching_memory["id"] if matching_memory else None
            )

            # Avoid duplicate pending suggestions.
            duplicate = connection.execute(
                """
                SELECT id FROM memory_suggestions
                WHERE content = ?
                  AND category = ?
                  AND status = 'pending'
                """,
                (content, category),
            ).fetchone()

            if duplicate:
                continue

            cursor = connection.execute(
                """
                INSERT INTO memory_suggestions (
                    conversation_id,
                    content,
                    category,
                    suggestion_type,
                    target_memory_id,
                    status,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, 'pending', ?)
                """,
                (
                    conversation_id,
                    content,
                    category,
                    suggestion_type,
                    target_memory_id,
                    _timestamp(),
                ),
            )

            suggestion = connection.execute(
                "SELECT * FROM memory_suggestions WHERE id = ?",
                (cursor.lastrowid,),
            ).fetchone()

            suggestions.append(dict(suggestion))

    return suggestions


def approve_suggestion(suggestion_id: int) -> dict | None:
    """
    Approve a pending suggestion.

    For updates, archive the old memory and create its replacement
    in the same database transaction.
    """
    with get_connection() as connection:
        suggestion = connection.execute(
            """
            SELECT * FROM memory_suggestions
            WHERE id = ? AND status = 'pending'
            """,
            (suggestion_id,),
        ).fetchone()

        if suggestion is None:
            return None

        if suggestion["suggestion_type"] == "update":
            target_id = suggestion["target_memory_id"]

            old_memory = connection.execute(
                """
                SELECT id FROM persistent_memories
                WHERE id = ? AND status = 'active'
                """,
                (target_id,),
            ).fetchone()

            if old_memory is None:
                raise ValueError(
                    "The memory targeted by this update is no longer active."
                )

            connection.execute(
                """
                UPDATE persistent_memories
                SET status = 'archived', updated_at = ?
                WHERE id = ? AND status = 'active'
                """,
                (_timestamp(), target_id),
            )

        now = _timestamp()

        cursor = connection.execute(
            """
            INSERT INTO persistent_memories (
                content,
                category,
                source_conversation_id,
                status,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, 'active', ?, ?)
            """,
            (
                suggestion["content"],
                suggestion["category"],
                suggestion["conversation_id"],
                now,
                now,
            ),
        )

        connection.execute(
            """
            UPDATE memory_suggestions
            SET status = 'approved'
            WHERE id = ? AND status = 'pending'
            """,
            (suggestion_id,),
        )

        memory = connection.execute(
            "SELECT * FROM persistent_memories WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

    return dict(memory)



def reject_suggestion(suggestion_id: int) -> dict | None:
    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE memory_suggestions
            SET status = 'rejected'
            WHERE id = ? AND status = 'pending'
            """,
            (suggestion_id,),
        )

        if cursor.rowcount == 0:
            return None

        suggestion = connection.execute(
            """
            SELECT * FROM memory_suggestions
            WHERE id = ?
            """,
            (suggestion_id,),
        ).fetchone()

    return dict(suggestion) if suggestion else None
