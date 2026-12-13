import pytest
from app.voice.audio.audio_processor import AudioProcessor

def test_analyzes_audio_metrics():
    metrics = AudioProcessor().analyze([1.0, -1.0, 0.0, 0.0], 4)
    assert metrics.peak == 1.0
    assert metrics.rms == pytest.approx((0.5) ** 0.5)
    assert metrics.duration_seconds == 1.0

def test_rejects_invalid_sample_rate():
    with pytest.raises(ValueError):
        AudioProcessor().analyze([0.1], 0)
