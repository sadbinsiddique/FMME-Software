from fastapi import APIRouter, Depends

from app.api.schemas import EmotionCreateRequest, EmotionResponse
from app.application.service import EmotionService
from app.main import get_emotion_service

router = APIRouter()


@router.post("/emotions", response_model=EmotionResponse)
def create_emotion(
    request: EmotionCreateRequest,
    service: EmotionService = Depends(get_emotion_service),
) -> EmotionResponse:
    return EmotionResponse.model_validate(
        service.create_emotion(label=request.label, intensity=request.intensity)
    )


@router.get("/emotions", response_model=list[EmotionResponse])
def list_emotions(
    service: EmotionService = Depends(get_emotion_service),
) -> list[EmotionResponse]:
    return [EmotionResponse.model_validate(emotion) for emotion in service.list_emotions()]
