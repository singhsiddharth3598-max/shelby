from abc import ABC, abstractmethod

class STTProvider(ABC):
    @abstractmethod
    def transcribe(self, audio) -> str:
        raise NotImplementedError
