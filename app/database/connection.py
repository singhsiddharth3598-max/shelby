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


@contextmanager
def get_connection():
    settings.database_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(settings.database_path)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()
