from app.voice.detection.vad import VoiceActivityDetector

def test_detects_speech_above_threshold():
    assert VoiceActivityDetector(0.02).contains_speech([0.1, -0.1])

def test_detects_silence_below_threshold():
    assert not VoiceActivityDetector(0.02).contains_speech([0.0, 0.001])
