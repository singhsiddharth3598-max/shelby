# Shelby — Stage 1 Architecture

## 1. Objective

Stage 1 establishes Shelby as an offline, locally running,
rule-based AI prototype.

No external LLM, internet dependency, cloud intelligence,
voice processing, or IoT integration is included in this stage.

## 2. Core Architecture

### Personas

- Original: observational intelligence.
- Shadow: strategic intelligence.
- Conversational Intelligence: context-aware conversational style.
- Synthesis: combines both perspectives into a recommendation.

### Identity

- Owner identity management.
- Contact management.
- Personalized address resolution.
- SQLite persistence.

### Conversation Engine

- Receives user input through FastAPI.
- Retrieves relevant approved memories.
- Passes context to Original and Shadow.
- Synthesizes their responses.
- Saves conversation history.

### Memory Engine

- Memory Analyzer identifies potential memories using deterministic rules.
- Memory Suggestion Manager creates pending suggestions.
- User approves or rejects suggestions.
- Approved memories are persisted in SQLite.
- Conflicting information creates an update suggestion.
- Approval archives the previous memory and creates its replacement.
- Context Retrieval Engine retrieves relevant active memories.

## 3. Memory Lifecycle

1. User sends a message.
2. Memory Analyzer identifies potential information.
3. Suggestion Manager creates a pending suggestion.
4. User reviews the suggestion.
5. User approves or rejects it.
6. Approved information becomes persistent memory.
7. Relevant memories are retrieved in future conversations.
8. Memories can be updated or archived through the API.

Rejected suggestions are not converted into persistent memories.

## 4. API Capabilities

### Core

- GET /health
- POST /debate

### Identity

- POST /identity/owner
- GET /identity/owner
- POST /identity/contacts
- GET /identity/contacts
- GET /identity/contacts/{contact_id}
- PATCH /identity/contacts/{contact_id}
- DELETE /identity/contacts/{contact_id}
- GET /identity/address/{name}

### Memory

- GET /memory
- GET /memory/{memory_id}
- PATCH /memory/{memory_id}
- DELETE /memory/{memory_id}

### Memory Suggestions

- GET /memory/suggestions
- GET /memory/suggestions/{suggestion_id}
- POST /memory/suggestions/{suggestion_id}/approve
- POST /memory/suggestions/{suggestion_id}/reject

DELETE /memory/{memory_id} archives a memory rather than
physically deleting its database record.

## 5. Persistence

SQLite stores:

- Conversations
- Owner identity
- Contacts
- Memory suggestions
- Persistent memories

Pytest uses isolated temporary SQLite databases.

## 6. Stage 1 Boundaries

Included:

- Offline rule-based intelligence.
- Local API.
- SQLite persistence.
- Persona debate and synthesis.
- Identity and contact management.
- Assisted memory management.

Deferred to future stages:

- Internet-based research.
- External LLM integration.
- Voice recognition and synthesis.
- Telephone calls.
- Microphone and speaker integration.
- IoT and cloud deployment.

## 7. Completion Criteria

- All automated tests pass.
- Memory lifecycle is verified.
- Identity and conversation persistence are verified.
- API error handling is tested.
- Offline operation is verified.
- Documentation is updated.
- Changes are merged into pre-prod.
