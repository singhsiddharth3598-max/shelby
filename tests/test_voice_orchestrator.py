from types import SimpleNamespace
from app.voice.conversation.voice_orchestrator import VoiceOrchestrator
from app.voice.activation.voice_state_manager import VoiceStateManager
from app.voice.transcription.stt_engine import STTEngine
from app.voice.transcription.simulated_stt_provider import SimulatedSTTProvider
from app.voice.synthesis.tts_engine import TTSEngine
from app.voice.synthesis.simulated_tts_provider import SimulatedTTSProvider
from app.voice.schemas.voice_schemas import VoiceState

def test_sleeping_orchestrator_ignores_normal_text():
    orchestrator = VoiceOrchestrator()
    result = orchestrator.handle_text("Tell me something")
    assert result["type"] == "ignored"
    assert result["state"] == VoiceState.STANDBY

def test_wake_command_activates_voice():
    orchestrator = VoiceOrchestrator()
    result = orchestrator.handle_text("Hey Shelby, wake up")
    assert result["state"] == VoiceState.ACTIVE

def test_sleep_command_returns_to_standby():
    manager = VoiceStateManager()
    manager.wake()
    orchestrator = VoiceOrchestrator(state_manager=manager)
    result = orchestrator.handle_text("stop listening")
    assert result["state"] == VoiceState.STANDBY

def test_active_audio_turn_uses_debate_and_tts():
    tts_provider = SimulatedTTSProvider()
    stt = STTEngine(SimulatedSTTProvider(["What should I focus on?"]))
    fake_result = SimpleNamespace(synthesis="Focus on the next step.", conversation_id=7)
    calls = []
    orchestrator = VoiceOrchestrator(
        state_manager=VoiceStateManager(VoiceState.ACTIVE),
        stt_engine=stt,
        tts_engine=TTSEngine(tts_provider),
        debate_handler=lambda text: (calls.append(text) or fake_result),
    )
    result = orchestrator.handle_audio([0.1])
    assert calls == ["What should I focus on?"]
    assert result["response"] == "Focus on the next step."
    assert tts_provider.spoken == ["Focus on the next step."]
