from app.voice.transcription.stt_engine import STTEngine
from app.voice.transcription.simulated_stt_provider import SimulatedSTTProvider

def test_transcribes_and_normalizes_text():
    engine = STTEngine(SimulatedSTTProvider(["  Hello   Sir  "]))
    assert engine.transcribe([]) == "Hello Sir"

def test_empty_queue_returns_empty_text():
    assert STTEngine(SimulatedSTTProvider()).transcribe([]) == ""
