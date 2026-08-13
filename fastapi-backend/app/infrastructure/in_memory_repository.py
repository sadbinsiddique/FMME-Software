from datetime import datetime, timezone
from threading import Lock
from typing import Sequence

from app.application.repository import EmotionRepository
from app.domain.emotion import Emotion


class InMemoryEmotionRepository(EmotionRepository):
    def __init__(self) -> None:
        self._items: list[Emotion] = []
        self._id_counter = 0
        self._lock = Lock()

    def add(self, label: str, intensity: int) -> Emotion:
        with self._lock:
            self._id_counter += 1
            emotion = Emotion(
                id=self._id_counter,
                label=label,
                intensity=intensity,
                created_at=datetime.now(timezone.utc),
            )
            self._items.append(emotion)
        return emotion

    def list_all(self) -> Sequence[Emotion]:
        return tuple(self._items)
