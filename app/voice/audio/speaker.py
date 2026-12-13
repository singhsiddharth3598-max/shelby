from abc import ABC, abstractmethod

class Speaker(ABC):
    @abstractmethod
    def play_text(self, text: str) -> None:
        raise NotImplementedError

class SimulatedSpeaker(Speaker):
    def __init__(self):
        self.spoken_text = []

    def play_text(self, text: str) -> None:
        self.spoken_text.append(text)
