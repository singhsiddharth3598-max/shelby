
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, status

from app.core.config import settings
from app.database.connection import initialize_database

from app.models.schemas import (
    DebateRequest,
    DebateResponse,
    HealthResponse,
    OwnerIdentityRequest,
    ContactCreateRequest,
    ContactUpdateRequest,
    ContactResponse,
    AddressResponse,
)

from app.services.debate import run_debate

from app.identity.user_identity import (
    set_owner_identity,
    get_owner_identity,
)
from app.identity.contact_manager import (
    add_contact,
    get_contact,
    get_all_contacts,
    update_contact,
    delete_contact,
)
from app.identity.address_resolver import resolve_address


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", mode="offline-rule-based")


@app.post("/debate", response_model=DebateResponse)
def debate(request: DebateRequest) -> DebateResponse:
    idea = request.idea.strip()

    if not idea:
        raise HTTPException(
            status_code=400,
            detail="Please provide an idea.",
        )

    return run_debate(idea)


# ---------------- OWNER IDENTITY ----------------

@app.post("/identity/owner")
def register_owner(request: OwnerIdentityRequest):
    try:
        return set_owner_identity(
            request.name,
            request.preferred_title,
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get("/identity/owner")
def retrieve_owner():
    owner = get_owner_identity()

    if owner is None:
        raise HTTPException(
            status_code=404,
            detail="Owner identity has not been configured.",
        )

    return owner


# ---------------- CONTACT MANAGEMENT ----------------

@app.post(
    "/identity/contacts",
    response_model=ContactResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_contact(request: ContactCreateRequest):
    try:
        return add_contact(
            name=request.name,
            relationship=request.relationship,
            preferred_title=request.preferred_title,
            preferred_name=request.preferred_name,
        )
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get(
    "/identity/contacts",
    response_model=list[ContactResponse],
)
def retrieve_contacts():
    return get_all_contacts()


@app.get(
    "/identity/contacts/{contact_id}",
    response_model=ContactResponse,
)
def retrieve_contact(contact_id: int):
    contact = get_contact(contact_id)

    if contact is None:
        raise HTTPException(
            status_code=404,
            detail="Contact not found.",
        )

    return contact


@app.patch(
    "/identity/contacts/{contact_id}",
    response_model=ContactResponse,
)
def modify_contact(
    contact_id: int,
    request: ContactUpdateRequest,
):
    contact = update_contact(
        contact_id=contact_id,
        relationship=request.relationship,
        preferred_title=request.preferred_title,
        preferred_name=request.preferred_name,
    )

    if contact is None:
        raise HTTPException(
            status_code=404,
            detail="Contact not found.",
        )

    return contact


@app.delete("/identity/contacts/{contact_id}")
def remove_contact(contact_id: int):
    deleted = delete_contact(contact_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Contact not found.",
        )

    return {"message": "Contact deleted successfully."}


# ---------------- ADDRESS RESOLUTION ----------------

@app.get(
    "/identity/address/{name}",
    response_model=AddressResponse,
)
def retrieve_address(name: str):
    if not name.strip():
        raise HTTPException(
            status_code=400,
            detail="Name cannot be empty.",
        )

    return AddressResponse(
        name=name,
        address=resolve_address(name),
    )
