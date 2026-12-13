from app.voice.activation.voice_state_manager import VoiceStateManager
from app.voice.schemas.voice_schemas import VoiceState

def test_starts_in_standby():
    assert VoiceStateManager().state == VoiceState.STANDBY

def test_wake_and_sleep_transitions():
    manager = VoiceStateManager()
    assert manager.wake() == VoiceState.ACTIVE
    assert manager.is_active
    assert manager.sleep() == VoiceState.STANDBY
    assert not manager.is_active
