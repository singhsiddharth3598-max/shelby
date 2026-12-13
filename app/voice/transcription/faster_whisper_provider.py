from faster_whisper import WhisperModel

from app.voice.transcription.stt_provider import STTProvider


class FasterWhisperSTTProvider(STTProvider):
    """Offline speech-to-text provider using Faster-Whisper."""

    def __init__(
        self,
        model_name: str = "base.en",
        device: str = "cpu",
        compute_type: str = "int8",
    ):
        self.model = WhisperModel(
            model_name,
            device=device,
            compute_type=compute_type,
        )

    def transcribe(self, audio) -> str:
        if audio is None:
            return ""

        segments, _ = self.model.transcribe(
            audio,
            beam_size=1,
            vad_filter=True,
        )

        return " ".join(
            segment.text.strip()
            for segment in segments
        ).strip()
