
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from app.core.config import settings


def initialize_database() -> None:
    settings.database_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(settings.database_path) as connection:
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

        connection.execute(
            """CREATE TABLE IF NOT EXISTS owner_identity (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                name TEXT NOT NULL,
                preferred_title TEXT NOT NULL,
                identity_role TEXT NOT NULL DEFAULT 'owner'
            )"""
        )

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


@contextmanager
def get_connection():
    settings.database_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(settings.database_path)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
