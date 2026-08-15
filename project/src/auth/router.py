from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .repository import AuthRepository
from .service import AuthService
from ..database import get_db
from ..users.schemas import UserLogin

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(payload: UserLogin, db: Session = Depends(get_db)) -> dict[str, str]:
    service = AuthService(AuthRepository(db))
    return service.login(payload)
