from dataclasses import dataclass
import math
from collections.abc import Sequence

@dataclass(frozen=True)
class AudioMetrics:
    rms: float
    peak: float
    duration_seconds: float

class AudioProcessor:
    """Processes normalized PCM samples represented as floats in [-1, 1]."""
    def analyze(self, samples: Sequence[float], sample_rate: int) -> AudioMetrics:
        if sample_rate <= 0:
            raise ValueError("sample_rate must be positive")
        if not samples:
            return AudioMetrics(0.0, 0.0, 0.0)
        values = [max(-1.0, min(1.0, float(sample))) for sample in samples]
        rms = math.sqrt(sum(value * value for value in values) / len(values))
        return AudioMetrics(rms, max(abs(value) for value in values), len(values) / sample_rate)

    def normalize(self, samples: Sequence[float]) -> list[float]:
        return [max(-1.0, min(1.0, float(sample))) for sample in samples]
