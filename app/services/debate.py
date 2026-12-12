from app.core.constants import MAX_IDEA_LENGTH
from app.models.schemas import DebateResponse
from app.personas.original import respond as original_respond
from app.personas.shadow import respond as shadow_respond
from app.services.synthesis import synthesize
from app.services.memory import save_conversation


def run_debate(idea: str) -> DebateResponse:
    if len(idea) > MAX_IDEA_LENGTH:
        raise ValueError(f"Idea must be {MAX_IDEA_LENGTH} characters or fewer.")

    original = original_respond(idea)
    shadow = shadow_respond(idea, original)
    final = synthesize(original, shadow)
    conversation_id = save_conversation(idea, original, shadow, final)

    return DebateResponse(
        conversation_id=conversation_id,
        idea=idea,
        original=original,
        shadow=shadow,
        synthesis=final,
        mode="offline-rule-based",
    )
