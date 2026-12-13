
import sqlite3
from contextlib import contextmanager

from app.core.config import settings


def initialize_database() -> None:
    settings.database_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(settings.database_path) as connection:

        # Existing conversation history
        connection.execute(
            """CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                idea TEXT NOT NULL,
                original_response TEXT NOT NULL,
                shadow_response TEXT NOT NULL,
                synthesis TEXT NOT NULL
            )"""
        )

        # Existing owner identity
        connection.execute(
            """CREATE TABLE IF NOT EXISTS owner_identity (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                name TEXT NOT NULL,
                preferred_title TEXT NOT NULL,
                identity_role TEXT NOT NULL DEFAULT 'owner'
            )"""
        )

        # Existing contacts
        connection.execute(
            """CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                relationship TEXT,
                preferred_title TEXT,
                preferred_name TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )"""
        )

        # New: Memory suggestions awaiting user approval
        connection.execute(
            """CREATE TABLE IF NOT EXISTS memory_suggestions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id INTEGER,
                content TEXT NOT NULL,
                category TEXT NOT NULL,
                suggestion_type TEXT NOT NULL DEFAULT 'new',
                target_memory_id INTEGER,
                status TEXT NOT NULL DEFAULT 'pending',
                created_at TEXT NOT NULL,

                FOREIGN KEY (conversation_id)
                    REFERENCES conversations(id),

                FOREIGN KEY (target_memory_id)
                    REFERENCES persistent_memories(id),

                CHECK (suggestion_type IN ('new', 'update')),
                CHECK (status IN ('pending', 'approved', 'rejected'))
            )"""
        )

        # New: Approved persistent memories
        connection.execute(
            """CREATE TABLE IF NOT EXISTS persistent_memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL,
                category TEXT NOT NULL,
                source_conversation_id INTEGER,
                status TEXT NOT NULL DEFAULT 'active',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,

                FOREIGN KEY (source_conversation_id)
                    REFERENCES conversations(id),

                CHECK (status IN ('active', 'archived'))
            )"""
        )


@contextmanager
def get_connection():
    settings.database_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(settings.database_path)
    connection.row_factory = sqlite3.Row

    # Enforce SQLite foreign key constraints.
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
