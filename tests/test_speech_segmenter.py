from app.voice.detection.speech_segmenter import SpeechSegmenter

def test_returns_segment_after_configured_silence():
    segmenter = SpeechSegmenter(silence_chunks=2)
    assert segmenter.push([1, 2], True) is None
    assert segmenter.push([], False) is None
    assert segmenter.push([], False) == [1, 2]

def test_flush_returns_unfinished_segment():
    segmenter = SpeechSegmenter()
    segmenter.push([3], True)
    assert segmenter.flush() == [3]
