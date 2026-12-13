class VoiceCommand:
    WAKE = "wake"
    SLEEP = "sleep"
    NONE = "none"

class VoiceCommandDetector:
    def __init__(self):
        self._wake = ("hey shelby wake up",)
        self._sleep = ("hey shelby go to sleep", "stop listening")

    @staticmethod
    def _normalize(text: str) -> str:
        return " ".join(text.lower().replace(",", "").replace(".", "").split())

    def detect(self, text: str) -> str:
        value = self._normalize(text)
        if any(phrase in value for phrase in self._wake):
            return VoiceCommand.WAKE
        if any(phrase in value for phrase in self._sleep):
            return VoiceCommand.SLEEP
        return VoiceCommand.NONE
