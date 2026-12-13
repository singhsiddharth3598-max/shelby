
from datetime import datetime, timezone

from app.database.connection import get_connection


def _timestamp() -> str:
    return datetime.now(timezone.utc).isoformat()


def _validate_text(value: str, field: str) -> str:
    value = value.strip()

    if not value:
        raise ValueError(f"{field} cannot be empty.")

    return value


# ---------------- MEMORY SUGGESTIONS ----------------

def create_suggestion(
    content: str,
    category: str,
    conversation_id: int | None = None,
    suggestion_type: str = "new",
    target_memory_id: int | None = None,
) -> dict:
    content = _validate_text(content, "Memory content")
    category = _validate_text(category, "Memory category")

    if suggestion_type not in ("new", "update"):
        raise ValueError("Invalid suggestion type.")

    if suggestion_type == "update" and target_memory_id is None:
        raise ValueError("Update suggestions require a target memory ID.")

    if suggestion_type == "new" and target_memory_id is not None:
        raise ValueError("New suggestions cannot have a target memory ID.")

    with get_connection() as connection:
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

        suggestion_id = cursor.lastrowid

        row = connection.execute(
            "SELECT * FROM memory_suggestions WHERE id = ?",
            (suggestion_id,),
        ).fetchone()

    return dict(row)


def get_suggestion(suggestion_id: int) -> dict | None:
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM memory_suggestions WHERE id = ?",
            (suggestion_id,),
        ).fetchone()

    return dict(row) if row else None


def get_suggestions(status: str | None = None) -> list[dict]:
    with get_connection() as connection:
        if status is None:
            rows = connection.execute(
                "SELECT * FROM memory_suggestions ORDER BY id DESC"
            ).fetchall()
        else:
            if status not in ("pending", "approved", "rejected"):
                raise ValueError("Invalid suggestion status.")

            rows = connection.execute(
                """
                SELECT * FROM memory_suggestions
                WHERE status = ?
                ORDER BY id DESC
                """,
                (status,),
            ).fetchall()

    return [dict(row) for row in rows]


def update_suggestion_status(
    suggestion_id: int,
    status: str,
) -> dict | None:
    if status not in ("approved", "rejected"):
        raise ValueError("Invalid suggestion status.")

    with get_connection() as connection:
        connection.execute(
            """
            UPDATE memory_suggestions
            SET status = ?
            WHERE id = ? AND status = 'pending'
            """,
            (status, suggestion_id),
        )

        row = connection.execute(
            "SELECT * FROM memory_suggestions WHERE id = ?",
            (suggestion_id,),
        ).fetchone()

    return dict(row) if row else None


# ---------------- PERSISTENT MEMORIES ----------------

def create_memory(
    content: str,
    category: str,
    source_conversation_id: int | None = None,
) -> dict:
    content = _validate_text(content, "Memory content")
    category = _validate_text(category, "Memory category")
    now = _timestamp()

    with get_connection() as connection:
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
            (content, category, source_conversation_id, now, now),
        )

        memory_id = cursor.lastrowid

        row = connection.execute(
            "SELECT * FROM persistent_memories WHERE id = ?",
            (memory_id,),
        ).fetchone()

    return dict(row)


def get_memory(memory_id: int) -> dict | None:
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM persistent_memories WHERE id = ?",
            (memory_id,),
        ).fetchone()

    return dict(row) if row else None


def get_memories(status: str = "active") -> list[dict]:
    if status not in ("active", "archived"):
        raise ValueError("Invalid memory status.")

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT * FROM persistent_memories
            WHERE status = ?
            ORDER BY id DESC
            """,
            (status,),
        ).fetchall()

    return [dict(row) for row in rows]



def update_memory(
    memory_id: int,
    content: str,
    category: str,
) -> dict | None:
    content = _validate_text(content, "Memory content")
    category = _validate_text(category, "Memory category")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE persistent_memories
            SET content = ?,
                category = ?,
                updated_at = ?
            WHERE id = ? AND status = 'active'
            """,
            (content, category, _timestamp(), memory_id),
        )

        if cursor.rowcount == 0:
            return None

        row = connection.execute(
            """
            SELECT * FROM persistent_memories
            WHERE id = ? AND status = 'active'
            """,
            (memory_id,),
        ).fetchone()

    return dict(row) if row else None


def archive_memory(memory_id: int) -> bool:
    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE persistent_memories
            SET status = 'archived',
                updated_at = ?
            WHERE id = ? AND status = 'active'
            """,
            (_timestamp(), memory_id),
        )

    return cursor.rowcount > 0
