from datetime import datetime, timezone
from app.database.connection import get_connection


def save_conversation(idea: str, original: str, shadow: str, synthesis: str) -> int:
    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO conversations
               (created_at, idea, original_response, shadow_response, synthesis)
               VALUES (?, ?, ?, ?, ?)""",
            (datetime.now(timezone.utc).isoformat(), idea, original, shadow, synthesis),
        )
        return int(cursor.lastrowid)


def get_recent_conversations(limit: int = 10) -> list[dict]:
    with get_connection() as connection:
        rows = connection.execute(
            """SELECT id, created_at, idea, original_response, shadow_response, synthesis
               FROM conversations ORDER BY id DESC LIMIT ?""",
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]
