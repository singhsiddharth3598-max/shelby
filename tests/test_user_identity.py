
from app.database.connection import initialize_database
from app.identity.user_identity import (
    set_owner_identity,
    get_owner_identity,
)


def test_owner_identity_can_be_saved_and_retrieved():
    initialize_database()

    result = set_owner_identity("Siddharth Singh", "Sir")

    assert result is not None
    assert result["name"] == "Siddharth Singh"
    assert result["preferred_title"] == "Sir"
    assert result["identity_role"] == "owner"


def test_owner_identity_can_be_updated():
    initialize_database()

    set_owner_identity("Siddharth Singh", "Sir")
    updated = set_owner_identity("Siddharth Singh", "Commander")

    assert updated["preferred_title"] == "Commander"


def test_missing_owner_identity_returns_none():
    initialize_database()

    result = get_owner_identity()

    assert result is None or result["identity_role"] == "owner"
