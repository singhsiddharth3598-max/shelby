from threading import RLock
from app.voice.schemas.voice_schemas import VoiceState

class VoiceStateManager:
    """Controls full voice processing; standby retains only wake-word detection."""
    def __init__(self, initial_state: VoiceState = VoiceState.STANDBY):
        self._state = initial_state
        self._lock = RLock()

    @property
    def state(self) -> VoiceState:
        with self._lock:
            return self._state

    @property
    def is_active(self) -> bool:
        return self.state == VoiceState.ACTIVE

    def wake(self) -> VoiceState:
        with self._lock:
            self._state = VoiceState.ACTIVE
            return self._state

    def sleep(self) -> VoiceState:
        with self._lock:
            self._state = VoiceState.STANDBY
            return self._state

    def set_state(self, state: VoiceState) -> VoiceState:
        with self._lock:
            self._state = VoiceState(state)
            return self._state
