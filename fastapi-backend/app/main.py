from fastapi import FastAPI

from app.application.service import EmotionService
from app.infrastructure.in_memory_repository import InMemoryEmotionRepository

_repository = InMemoryEmotionRepository()
_service = EmotionService(_repository)


def get_emotion_service() -> EmotionService:
    return _service


app = FastAPI(title="FMME FastAPI Backend", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


from app.api.routes import router as emotion_router  # noqa: E402

app.include_router(emotion_router)
