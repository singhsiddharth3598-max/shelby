from abc import ABC, abstractmethod
from collections.abc import Sequence

class Microphone(ABC):
    @abstractmethod
    def read(self) -> Sequence[float]:
        raise NotImplementedError

class SimulatedMicrophone(Microphone):
    def __init__(self, samples=None):
        self._samples = list(samples or [])

    def feed(self, samples):
        self._samples.extend(samples)

    def read(self):
        samples, self._samples = self._samples, []
        return samples
