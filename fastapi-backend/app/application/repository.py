from abc import ABC, abstractmethod
from typing import Sequence

from app.domain.emotion import Emotion


class EmotionRepository(ABC):
    @abstractmethod
    def add(self, label: str, intensity: int) -> Emotion:
        raise NotImplementedError

    @abstractmethod
    def list_all(self) -> Sequence[Emotion]:
        raise NotImplementedError
