
from threading import Lock

import numpy as np
import sounddevice as sd
from kokoro import KPipeline

from app.voice.synthesis.tts_provider import TTSProvider


class KokoroTTSProvider(TTSProvider):
    """
    Local Kokoro text-to-speech provider.

    Uses the selected British male voice: bm_george.
    """

    def __init__(
        self,
        voice: str = "bm_george",
        speed: float = 0.95,
        sample_rate: int = 24000,
    ):
        self.voice = voice
        self.speed = speed
        self.sample_rate = sample_rate

        self.pipeline = KPipeline(lang_code="b")
        self._lock = Lock()

    def speak(self, text: str) -> None:
        if not text or not text.strip():
            return

        with self._lock:
            audio_chunks = []

            for _, _, audio in self.pipeline(
                text.strip(),
                voice=self.voice,
                speed=self.speed,
            ):
                if hasattr(audio, "cpu"):
                    audio = audio.cpu().numpy()

                audio_chunks.append(
                    np.asarray(audio, dtype=np.float32)
                )

            if not audio_chunks:
                return

            audio = np.concatenate(audio_chunks)

            sd.play(audio, samplerate=self.sample_rate)
            sd.wait()
