class WakeWordDetector:
    """Deterministic text adapter for tests; replace with an on-device audio detector later."""
    def __init__(self, phrases=None):
        self.phrases = tuple(p.lower() for p in (phrases or ["hey shelby wake up"]))

    def detect(self, text: str) -> bool:
        normalized = " ".join(text.lower().strip().replace(",", "").replace(".", "").split())
        return any(phrase in normalized for phrase in self.phrases)
