
import pytest

from app.database.connection import get_connection, initialize_database
from app.identity.contact_manager import (
    add_contact,
    get_contact,
    get_all_contacts,
    update_contact,
    delete_contact,
)


@pytest.fixture(autouse=True)
def clean_contacts():
    initialize_database()

    with get_connection() as connection:
        connection.execute("DELETE FROM contacts")


def test_add_contact():
    contact = add_contact(
        name="Jennifer",
        relationship="Friend",
        preferred_title="Miss",
        preferred_name="Jen",
    )

    assert contact["name"] == "Jennifer"
    assert contact["relationship"] == "Friend"
    assert contact["preferred_title"] == "Miss"
    assert contact["preferred_name"] == "Jen"


def test_get_contact():
    created = add_contact("Jennifer")

    contact = get_contact(created["id"])

    assert contact is not None
    assert contact["name"] == "Jennifer"


def test_get_all_contacts():
    add_contact("Jennifer")
    add_contact("Robert")

    contacts = get_all_contacts()

    assert len(contacts) == 2
    assert [contact["name"] for contact in contacts] == [
        "Jennifer",
        "Robert",
    ]


def test_update_contact():
    created = add_contact("Jennifer", relationship="Friend")

    updated = update_contact(
        created["id"],
        relationship="Colleague",
        preferred_title="Ms.",
        preferred_name="Jen",
    )

    assert updated is not None
    assert updated["relationship"] == "Colleague"
    assert updated["preferred_title"] == "Ms."
    assert updated["preferred_name"] == "Jen"


def test_delete_contact():
    created = add_contact("Jennifer")

    deleted = delete_contact(created["id"])

    assert deleted is True
    assert get_contact(created["id"]) is None


def test_delete_nonexistent_contact():
    assert delete_contact(99999) is False


def test_add_contact_rejects_empty_name():
    with pytest.raises(ValueError):
        add_contact("   ")
