from typing import Sequence

from app.application.repository import EmotionRepository
from app.domain.emotion import Emotion


class EmotionService:
    def __init__(self, repository: EmotionRepository) -> None:
        self._repository = repository

    def create_emotion(self, label: str, intensity: int) -> Emotion:
        return self._repository.add(label=label, intensity=intensity)

    def list_emotions(self) -> Sequence[Emotion]:
        return self._repository.list_all()
