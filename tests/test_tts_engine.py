from app.voice.synthesis.tts_engine import TTSEngine
from app.voice.synthesis.simulated_tts_provider import SimulatedTTSProvider

def test_speaks_non_empty_text():
    provider = SimulatedTTSProvider()
    TTSEngine(provider).speak("Hello, Sir.")
    assert provider.spoken == ["Hello, Sir."]

def test_ignores_empty_text():
    provider = SimulatedTTSProvider()
    TTSEngine(provider).speak("  ")
    assert provider.spoken == []
