
import numpy as np

from app.voice.synthesis import kokoro_tts_provider
from app.voice.transcription import faster_whisper_provider


def test_kokoro_speaks_generated_audio(monkeypatch):
    class FakePipeline:
        def __init__(self, lang_code):
            assert lang_code == "b"

        def __call__(self, text, voice, speed):
            yield ("", "", np.array([0.1, 0.2], dtype=np.float32))
            yield ("", "", np.array([0.3], dtype=np.float32))

    played = {}

    monkeypatch.setattr(
        kokoro_tts_provider,
        "KPipeline",
        FakePipeline,
    )
    monkeypatch.setattr(
        kokoro_tts_provider.sd,
        "play",
        lambda audio, samplerate: played.update(
            audio=audio,
            samplerate=samplerate,
        ),
    )
    monkeypatch.setattr(
        kokoro_tts_provider.sd,
        "wait",
        lambda: None,
    )

    provider = kokoro_tts_provider.KokoroTTSProvider()
    provider.speak("Hello, Sir.")

    assert np.allclose(played["audio"], [0.1, 0.2, 0.3])
    assert played["samplerate"] == 24000


def test_kokoro_ignores_empty_text(monkeypatch):
    provider = kokoro_tts_provider.KokoroTTSProvider.__new__(
        kokoro_tts_provider.KokoroTTSProvider
    )

    monkeypatch.setattr(
        kokoro_tts_provider.sd,
        "play",
        lambda *args, **kwargs: (_ for _ in ()).throw(
            AssertionError("Audio should not play")
        ),
    )

    provider.speak("  ")


def test_faster_whisper_transcribes_audio(monkeypatch):
    class FakeSegment:
        def __init__(self, text):
            self.text = text

    class FakeModel:
        def transcribe(self, audio, beam_size, vad_filter):
            assert beam_size == 1
            assert vad_filter is True
            return [
                FakeSegment(" Hello "),
                FakeSegment(" Sir. "),
            ], None

    monkeypatch.setattr(
        faster_whisper_provider,
        "WhisperModel",
        lambda *args, **kwargs: FakeModel(),
    )

    provider = faster_whisper_provider.FasterWhisperSTTProvider()
    assert provider.transcribe(np.zeros(16000, dtype=np.float32)) == (
        "Hello Sir."
    )


def test_faster_whisper_handles_missing_audio(monkeypatch):
    provider = faster_whisper_provider.FasterWhisperSTTProvider.__new__(
        faster_whisper_provider.FasterWhisperSTTProvider
    )

    assert provider.transcribe(None) == ""
