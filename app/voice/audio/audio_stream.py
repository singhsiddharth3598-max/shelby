from collections.abc import Iterator, Sequence

class AudioStream:
    """Small adapter around sample chunks; hardware capture is intentionally separate."""
    def __init__(self, chunks=None):
        self._chunks = list(chunks or [])

    def add_chunk(self, samples: Sequence[float]) -> None:
        self._chunks.append(list(samples))

    def __iter__(self) -> Iterator[Sequence[float]]:
        while self._chunks:
            yield self._chunks.pop(0)
