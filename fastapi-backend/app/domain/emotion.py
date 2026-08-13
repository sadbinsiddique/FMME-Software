from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Emotion:
    id: int
    label: str
    intensity: int
    created_at: datetime
