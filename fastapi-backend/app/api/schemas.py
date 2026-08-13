from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class EmotionCreateRequest(BaseModel):
    label: str = Field(min_length=2, max_length=50)
    intensity: int = Field(ge=0, le=100)

    @field_validator("label")
    @classmethod
    def normalize_label(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("label must not be blank")
        return cleaned


class EmotionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    label: str
    intensity: int
    created_at: datetime
