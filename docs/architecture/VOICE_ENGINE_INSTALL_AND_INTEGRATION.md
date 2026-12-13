# Shelby Voice Engine — installation and integration

## Scope of this milestone

This package adds a deterministic, testable voice-processing foundation. The STT/TTS providers are simulated. The wake-word detector currently accepts text input for deterministic tests; it is **not** an always-on acoustic wake-word model. Hardware microphone capture, real offline STT, real TTS, and Windows background-service hosting are later provider/infrastructure integrations.

No new Python dependencies are required.

## 1. Copy files

Extract this archive into the Shelby project root, preserving folders. It adds the files under `app/voice/` and the listed tests under `tests/`.

It does not overwrite `app/main.py`, database code, Stage 1 services, or your existing tests.

## 2. Add voice API routes to app/main.py

Add these imports alongside your other imports:

```python
from app.voice.activation.voice_state_manager import VoiceStateManager
from app.voice.conversation.voice_orchestrator import VoiceOrchestrator
from app.voice.schemas.voice_schemas import (
    TranscriptRequest,
    VoiceStatusResponse,
    VoiceTurnResponse,
    VoiceState,
)
```

After `app = FastAPI(...)`, add:

```python
voice_state_manager = VoiceStateManager()
voice_orchestrator = VoiceOrchestrator(state_manager=voice_state_manager)

@app.get("/voice/status", response_model=VoiceStatusResponse)
def get_voice_status():
    return VoiceStatusResponse(state=voice_state_manager.state)

@app.post("/voice/wake", response_model=VoiceStatusResponse)
def wake_voice():
    voice_state_manager.wake()
    return VoiceStatusResponse(state=voice_state_manager.state)

@app.post("/voice/sleep", response_model=VoiceStatusResponse)
def sleep_voice():
    voice_state_manager.sleep()
    return VoiceStatusResponse(state=voice_state_manager.state)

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
```

The API begins in standby. Call `POST /voice/wake` before sending a normal message to `POST /voice/text`. The sleep command returns it to standby.

This is a text-driven simulation endpoint, not live microphone streaming.

## 3. Test

```powershell
python -m pytest -v
```

The new tests cover state transitions, wake phrase matching, audio metrics, VAD, speech segmentation, simulated STT/TTS, and orchestration. Existing Stage 1 tests should remain intact.

## 4. Manual API check

Start the app:

```powershell
uvicorn app.main:app --reload
```

Then use `/docs`:
- `GET /voice/status`
- `POST /voice/wake`
- `POST /voice/text` with `{"text":"What should I focus on today?"}`
- `POST /voice/sleep`

## Important behavior

- Standby ignores ordinary text.
- Wake phrase activates full voice processing.
- "stop listening" and "Hey Shelby, go to sleep" return to standby.
- This prototype does not continuously record or transcribe audio.
- The simulated wake detector is not a production microphone wake-word detector.
- No automatic machine shutdown or microphone hardware mute is implemented.
