from fastapi import HTTPException, status

from src.core.security import create_access_token, verify_password
from src.users.models import User
from src.auth.repository import AuthRepository
from src.users.schemas import UserLogin


class AuthService:
    def __init__(self, repository: AuthRepository):
        self.repository = repository

    def login(self, payload: UserLogin) -> dict[str, str]:
        user = self.repository.get_user_by_email(str(payload.email))
        if not user or not verify_password(payload.password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

        token = create_access_token(subject=user.email)
        return {"access_token": token, "token_type": "bearer"}

    def get_current_user(self, user: User) -> User:
        return user
