from app.voice.audio.audio_processor import AudioProcessor

class VoiceActivityDetector:
    def __init__(self, threshold: float = 0.02):
        if threshold < 0:
            raise ValueError("threshold cannot be negative")
        self.threshold = threshold
        self.processor = AudioProcessor()

    def contains_speech(self, samples, sample_rate: int = 16000) -> bool:
        return self.processor.analyze(samples, sample_rate).rms >= self.threshold
