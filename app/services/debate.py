
from app.core.constants import MAX_IDEA_LENGTH
from app.models.schemas import DebateResponse

from app.personas.original import respond as original_respond
from app.personas.shadow import respond as shadow_respond
from app.personas.conversational_intelligence import get_banter

from app.services.synthesis import synthesize
from app.services.memory import save_conversation


def run_debate(idea: str) -> DebateResponse:
    if len(idea) > MAX_IDEA_LENGTH:
        raise ValueError(f"Idea must be {MAX_IDEA_LENGTH} characters or fewer.")

    # 1. Observational intelligence
    original = original_respond(idea)

    # 2. Strategic intelligence
    shadow = shadow_respond(idea, original)

    # 3. Combine both perspectives
    final = synthesize(original, shadow, idea)

    # 4. Apply context-aware conversational intelligence
    banter = get_banter(idea)

    if banter:
        final = f"{banter}\n\n{final}"

    # 5. Persist the complete conversation
    conversation_id = save_conversation(
        idea,
        original,
        shadow,
        final,
    )

    # 6. Return the existing API response structure
    return DebateResponse(
        conversation_id=conversation_id,
        idea=idea,
        original=original,
        shadow=shadow,
        synthesis=final,
        mode="offline-rule-based",
    )

