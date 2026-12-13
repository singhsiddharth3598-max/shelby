from app.voice.transcription.stt_provider import STTProvider

class STTEngine:
    def __init__(self, provider: STTProvider):
        self.provider = provider

    def transcribe(self, audio) -> str:
        text = self.provider.transcribe(audio)
        return " ".join((text or "").strip().split())
