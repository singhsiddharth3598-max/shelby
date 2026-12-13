class SpeechSegmenter:
    """Groups consecutive speech chunks and closes a segment on silence."""
    def __init__(self, silence_chunks: int = 2):
        if silence_chunks < 1:
            raise ValueError("silence_chunks must be at least 1")
        self.silence_chunks = silence_chunks
        self._current = []
        self._silence = 0

    def push(self, chunk, is_speech: bool):
        completed = None
        if is_speech:
            self._current.extend(chunk)
            self._silence = 0
        elif self._current:
            self._silence += 1
            if self._silence >= self.silence_chunks:
                completed = self._current
                self._current = []
                self._silence = 0
        return completed

    def flush(self):
        completed, self._current = self._current, []
        self._silence = 0
        return completed or None
