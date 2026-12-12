
from datetime import datetime, timezone

from app.database.connection import get_connection


def add_contact(
    name: str,
    relationship: str | None = None,
    preferred_title: str | None = None,
    preferred_name: str | None = None,
) -> dict:
    """Register a new contact in Shelby's memory."""

    name = name.strip()

    if not name:
        raise ValueError("Contact name cannot be empty.")

    now = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO contacts (
                name,
                relationship,
                preferred_title,
                preferred_name,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                name,
                relationship,
                preferred_title,
                preferred_name,
                now,
                now,
            ),
        )

        contact_id = cursor.lastrowid

    return get_contact(contact_id)


def get_contact(contact_id: int) -> dict | None:
    """Retrieve a contact using their database ID."""

    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT id, name, relationship, preferred_title,
                   preferred_name, created_at, updated_at
            FROM contacts
            WHERE id = ?
            """,
            (contact_id,),
        ).fetchone()

    return dict(row) if row else None


def get_all_contacts() -> list[dict]:
    """Retrieve all registered contacts."""

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT id, name, relationship, preferred_title,
                   preferred_name, created_at, updated_at
            FROM contacts
            ORDER BY name COLLATE NOCASE
            """
        ).fetchall()

    return [dict(row) for row in rows]


def update_contact(
    contact_id: int,
    relationship: str | None = None,
    preferred_title: str | None = None,
    preferred_name: str | None = None,
) -> dict | None:
    """Update a contact's preferences."""

    now = datetime.now(timezone.utc).isoformat()

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE contacts
            SET relationship = ?,
                preferred_title = ?,
                preferred_name = ?,
                updated_at = ?
            WHERE id = ?
            """,
            (
                relationship,
                preferred_title,
                preferred_name,
                now,
                contact_id,
            ),
        )

        if cursor.rowcount == 0:
            return None

    return get_contact(contact_id)


def delete_contact(contact_id: int) -> bool:
    """Delete a registered contact."""

    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM contacts WHERE id = ?",
            (contact_id,),
        )

    return cursor.rowcount > 0
