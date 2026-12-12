
import pytest
from types import SimpleNamespace

from app.database import connection


@pytest.fixture(autouse=True)
def isolated_database(tmp_path, monkeypatch):
    """
    Give every test its own temporary SQLite database.
    The real development database remains untouched.
    """
    test_database_path = tmp_path / "test_shelby.db"

    monkeypatch.setattr(
        connection,
        "settings",
        SimpleNamespace(database_path=test_database_path),
    )

    print(f"\n[TEST DATABASE] {connection.settings.database_path}")
    connection.initialize_database()
