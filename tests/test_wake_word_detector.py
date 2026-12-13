from app.voice.activation.wake_word_detector import WakeWordDetector

def test_detects_wake_phrase_case_insensitively():
    assert WakeWordDetector().detect("Hey Shelby, wake up!")

def test_ignores_unrelated_text():
    assert not WakeWordDetector().detect("Good morning Shelby")
