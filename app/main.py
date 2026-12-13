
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
    MemorySuggestionResponse,
    MemoryResponse,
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

from app.memory.memory_repository import (
    get_suggestion,
    get_suggestions,
    get_memory,
    get_memories,
)

from app.memory.memory_suggestion_manager import (
    approve_suggestion,
    reject_suggestion,
)


from app.models.schemas import (
    MemorySuggestionResponse,
    MemoryResponse,
    MemoryUpdateRequest,
)

from app.memory.memory_repository import (
    update_memory,
    archive_memory,
)

from app.memory.memory_suggestion_manager import (
    approve_suggestion,
    reject_suggestion,
)

from app.voice.activation.voice_state_manager import VoiceStateManager
from app.voice.conversation.voice_orchestrator import VoiceOrchestrator
from app.voice.schemas.voice_schemas import (
    TranscriptRequest,
    VoiceStatusResponse,
)

from app.voice.synthesis.tts_engine import TTSEngine
from app.voice.synthesis.kokoro_tts_provider import KokoroTTSProvider

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)

# ---------------- VOICE ENGINE ----------------

voice_state_manager = VoiceStateManager()

tts_provider = KokoroTTSProvider(
    voice="bm_george",
    speed=0.95,
)

tts_engine = TTSEngine(provider=tts_provider)

voice_orchestrator = VoiceOrchestrator(
    state_manager=voice_state_manager,
    tts_engine=tts_engine,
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


# ---------------- MEMORY MANAGEMENT ----------------

@app.get(
    "/memory/suggestions",
    response_model=list[MemorySuggestionResponse],
)
def retrieve_memory_suggestions(
    suggestion_status: str = "pending",
):
    try:
        return get_suggestions(suggestion_status)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get(
    "/memory/suggestions/{suggestion_id}",
    response_model=MemorySuggestionResponse,
)
def retrieve_memory_suggestion(suggestion_id: int):
    suggestion = get_suggestion(suggestion_id)

    if suggestion is None:
        raise HTTPException(
            status_code=404,
            detail="Memory suggestion not found.",
        )

    return suggestion


@app.get(
    "/memory",
    response_model=list[MemoryResponse],
)
def retrieve_memories(
    memory_status: str = "active",
):
    try:
        return get_memories(memory_status)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get(
    "/memory/{memory_id}",
    response_model=MemoryResponse,
)
def retrieve_memory(memory_id: int):
    memory = get_memory(memory_id)

    if memory is None:
        raise HTTPException(
            status_code=404,
            detail="Memory not found.",
        )

    return memory


# ---------------- MEMORY SUGGESTION ACTIONS ----------------

@app.post(
    "/memory/suggestions/{suggestion_id}/approve",
    response_model=MemoryResponse,
)
def approve_memory_suggestion(suggestion_id: int):
    try:
        memory = approve_suggestion(suggestion_id)
    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error),
        )

    if memory is None:
        raise HTTPException(
            status_code=404,
            detail="Pending memory suggestion not found.",
        )

    return memory


@app.post(
    "/memory/suggestions/{suggestion_id}/reject",
    response_model=MemorySuggestionResponse,
)
def reject_memory_suggestion(suggestion_id: int):
    suggestion = reject_suggestion(suggestion_id)

    if suggestion is None:
        raise HTTPException(
            status_code=404,
            detail="Memory suggestion not found.",
        )

    return suggestion


# ---------------- MEMORY UPDATE ----------------

@app.patch(
    "/memory/{memory_id}",
    response_model=MemoryResponse,
)
def modify_memory(
    memory_id: int,
    request: MemoryUpdateRequest,
):
    existing_memory = get_memory(memory_id)

    if existing_memory is None:
        raise HTTPException(
            status_code=404,
            detail="Memory not found.",
        )

    if existing_memory["status"] != "active":
        raise HTTPException(
            status_code=409,
            detail="Archived memories cannot be updated.",
        )

    try:
        memory = update_memory(
            memory_id=memory_id,
            content=(
                request.content
                if request.content is not None
                else existing_memory["content"]
            ),
            category=(
                request.category
                if request.category is not None
                else existing_memory["category"]
            ),
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    if memory is None:
        raise HTTPException(
            status_code=409,
            detail="Memory could not be updated.",
        )

    return memory


# ---------------- MEMORY ARCHIVAL ----------------

@app.delete("/memory/{memory_id}")
def remove_memory(memory_id: int):
    archived = archive_memory(memory_id)

    if not archived:
        raise HTTPException(
            status_code=404,
            detail="Active memory not found.",
        )

    return {
        "message": "Memory archived successfully.",
        "memory_id": memory_id,
        "status": "archived",
    }

# ---------------- VOICE MANAGEMENT ----------------

@app.get("/voice/status", response_model=VoiceStatusResponse)
def get_voice_status():
    return VoiceStatusResponse(
        state=voice_state_manager.state,
    )


@app.post("/voice/wake", response_model=VoiceStatusResponse)
def wake_voice():
    voice_state_manager.wake()

    return VoiceStatusResponse(
        state=voice_state_manager.state,
    )


@app.post("/voice/sleep", response_model=VoiceStatusResponse)
def sleep_voice():
    voice_state_manager.sleep()

    return VoiceStatusResponse(
        state=voice_state_manager.state,
    )


@app.post("/voice/text")
def process_voice_text(request: TranscriptRequest):
    result = voice_orchestrator.handle_text(request.text)

    if result["type"] == "turn":
        debate_result = result["result"]

        return {
            "type": "turn",
            "transcript": request.text,
            "response": result["response"],
            "conversation_id": debate_result.conversation_id,
            "state": result["state"],
        }

    return {
        "type": result["type"],
        "transcript": request.text,
        "response": result["response"],
        "conversation_id": None,
        "state": result["state"],
    }

