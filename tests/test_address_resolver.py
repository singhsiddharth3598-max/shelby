
import pytest

from app.database.connection import get_connection, initialize_database
from app.identity.user_identity import set_owner_identity
from app.identity.contact_manager import add_contact
from app.identity.address_resolver import resolve_address


@pytest.fixture(autouse=True)
def clean_identity_data():
    initialize_database()

    with get_connection() as connection:
        connection.execute("DELETE FROM contacts")
        connection.execute("DELETE FROM owner_identity")


def test_resolve_owner_address():
    set_owner_identity("Siddharth Singh", "Sir")

    assert resolve_address("Siddharth Singh") == "Sir"


def test_resolve_owner_case_insensitively():
    set_owner_identity("Siddharth Singh", "Sir")

    assert resolve_address("siddharth singh") == "Sir"


def test_resolve_contact_with_title():
    add_contact(
        name="Jennifer",
        preferred_title="Miss",
        preferred_name="Jen",
    )

    assert resolve_address("Jennifer") == "Miss Jen"


def test_resolve_contact_without_title():
    add_contact(name="Robert")

    assert resolve_address("Robert") == "Robert"


def test_resolve_unknown_person():
    assert resolve_address("Alex") == "Alex"


def test_resolve_empty_name():
    assert resolve_address("   ") == "there"
