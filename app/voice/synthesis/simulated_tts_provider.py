from app.voice.synthesis.tts_provider import TTSProvider

class SimulatedTTSProvider(TTSProvider):
    def __init__(self):
        self.spoken = []

    def speak(self, text: str) -> None:
        self.spoken.append(text)
