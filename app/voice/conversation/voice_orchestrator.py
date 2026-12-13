from app.services.debate import run_debate
from app.voice.activation.command_detector import VoiceCommand, VoiceCommandDetector
from app.voice.activation.voice_state_manager import VoiceStateManager
from app.voice.schemas.voice_schemas import VoiceState

class VoiceOrchestrator:
    def __init__(self, state_manager=None, command_detector=None, stt_engine=None, tts_engine=None, debate_handler=None):
        self.state_manager = state_manager or VoiceStateManager()
        self.command_detector = command_detector or VoiceCommandDetector()
        self.stt_engine = stt_engine
        self.tts_engine = tts_engine
        self.debate_handler = debate_handler or run_debate

    def handle_text(self, text: str):
        command = self.command_detector.detect(text)
        if command == VoiceCommand.WAKE:
            self.state_manager.wake()
            return {"type": "state", "state": self.state_manager.state, "response": "I'm awake, Sir."}
        if command == VoiceCommand.SLEEP:
            self.state_manager.sleep()
            return {"type": "state", "state": self.state_manager.state, "response": "Standing by, Sir."}
        if not self.state_manager.is_active:
            return {"type": "ignored", "state": self.state_manager.state, "response": None}
        result = self.debate_handler(text.strip())
        response = result.synthesis
        if self.tts_engine:
            self.tts_engine.speak(response)
        return {"type": "turn", "state": VoiceState.ACTIVE, "result": result, "response": response}

    def handle_audio(self, audio):
        if not self.state_manager.is_active:
            return {"type": "ignored", "state": self.state_manager.state, "response": None}
        if self.stt_engine is None:
            raise RuntimeError("STT engine is not configured")
        transcript = self.stt_engine.transcribe(audio)
        if not transcript:
            return {"type": "empty", "state": self.state_manager.state, "response": None}
        return self.handle_text(transcript)
