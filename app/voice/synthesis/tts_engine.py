from app.voice.synthesis.tts_provider import TTSProvider

class TTSEngine:
    def __init__(self, provider: TTSProvider):
        self.provider = provider

    def speak(self, text: str) -> None:
        if not text or not text.strip():
            return
        self.provider.speak(text.strip())
