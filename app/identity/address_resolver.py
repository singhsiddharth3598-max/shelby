
from app.identity.user_identity import get_owner_identity
from app.identity.contact_manager import get_all_contacts


def resolve_address(name: str) -> str:
    """
    Resolve how Shelby should address a person.

    Priority:
    1. Primary owner identity.
    2. Registered contact preferences.
    3. Unknown person fallback.
    """

    name = name.strip()

    if not name:
        return "there"

    owner = get_owner_identity()

    if owner and owner["name"].casefold() == name.casefold():
        return owner["preferred_title"]

    contacts = get_all_contacts()

    for contact in contacts:
        if contact["name"].casefold() == name.casefold():
            preferred_name = (
                contact["preferred_name"] or contact["name"]
            )
            preferred_title = contact["preferred_title"]

            if preferred_title:
                return f"{preferred_title} {preferred_name}"

            return preferred_name

    return name
