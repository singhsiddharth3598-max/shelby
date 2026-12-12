
from app.core.constants import MAX_IDEA_LENGTH
from app.models.schemas import DebateResponse

from app.personas.original import respond as original_respond
from app.personas.shadow import respond as shadow_respond
from app.personas.conversational_intelligence import get_banter

from app.services.synthesis import synthesize
from app.services.memory import save_conversation

from app.memory.memory_analyzer import analyze_message
from app.memory.memory_retrieval import retrieve_relevant_memories
from app.memory.memory_suggestion_manager import suggest_memories


def run_debate(idea: str) -> DebateResponse:
    if len(idea) > MAX_IDEA_LENGTH:
        raise ValueError(
            f"Idea must be {MAX_IDEA_LENGTH} characters or fewer."
        )

    # 1. Retrieve relevant approved memories.
    memory_context = retrieve_relevant_memories(idea)

    # 2. Original analyzes the message with relevant context.
    original = original_respond(
        idea,
        memory_context=memory_context,
    )

    # 3. Shadow evaluates Original's observations using the same context.
    shadow = shadow_respond(
        idea,
        original,
        memory_context=memory_context,
    )

    # 4. Combine both perspectives.
    final = synthesize(original, shadow, idea)

    # 5. Apply context-aware conversational intelligence.
    banter = get_banter(idea)

    if banter:
        final = f"{banter}\n\n{final}"

    # 6. Persist the complete conversation.
    conversation_id = save_conversation(
        idea,
        original,
        shadow,
        final,
    )

    # 7. Identify potential memories from the user's message.
    memory_candidates = analyze_message(idea)

    # 8. Create pending suggestions.
    # Nothing is automatically approved or persisted as a memory.
    if memory_candidates:
        suggest_memories(
            memory_candidates,
            conversation_id=conversation_id,
        )

    # 9. Return the existing API response structure.
    return DebateResponse(
        conversation_id=conversation_id,
        idea=idea,
        original=original,
        shadow=shadow,
        synthesis=final,
        mode="offline-rule-based",
    )
