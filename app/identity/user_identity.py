
from app.database.connection import get_connection


def set_owner_identity(name: str, preferred_title: str = "Sir") -> dict:
    """Create or update Shelby's primary owner identity."""

    name = name.strip()
    preferred_title = preferred_title.strip()

    if not name:
        raise ValueError("Owner name cannot be empty.")

    if not preferred_title:
        raise ValueError("Owner title cannot be empty.")

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO owner_identity (id, name, preferred_title, identity_role)
            VALUES (1, ?, ?, 'owner')
            ON CONFLICT(id) DO UPDATE SET
                name = excluded.name,
                preferred_title = excluded.preferred_title
            """,
            (name, preferred_title),
        )

    return get_owner_identity()


def get_owner_identity() -> dict | None:
    """Retrieve Shelby's primary owner identity."""

    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT id, name, preferred_title, identity_role
            FROM owner_identity
            WHERE id = 1
            """
        ).fetchone()

    return dict(row) if row else None
