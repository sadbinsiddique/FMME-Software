from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.auth.repository import AuthRepository
from src.auth.service import AuthService
from src.database import get_db
from src.users.schemas import UserLogin

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(payload: UserLogin, db: Session = Depends(get_db)) -> dict[str, str]:
    service = AuthService(AuthRepository(db))
    return service.login(payload)
