from app.voice.transcription.stt_provider import STTProvider

class SimulatedSTTProvider(STTProvider):
    """Returns queued transcripts; useful for deterministic integration tests."""
    def __init__(self, transcripts=None):
        self._transcripts = list(transcripts or [])

    def queue(self, text: str):
        self._transcripts.append(text)

    def transcribe(self, audio) -> str:
        if not self._transcripts:
            return ""
        return self._transcripts.pop(0)
