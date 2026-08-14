from fastapi import HTTPException, status

from src.core.security import hash_password, verify_password
from src.users.models import User
from src.users.repository import UserRepository
from src.users.schemas import UserCreate, UserUpdate


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def get_by_id(self, user_id: int) -> User | None:
        return self.repository.get_by_id(user_id)

    def get_by_email(self, email: str) -> User | None:
        return self.repository.get_by_email(email)

    def create(self, payload: UserCreate) -> User:
        if self.get_by_email(payload.email):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

        user = User(
            email=str(payload.email),
            username=payload.username,
            hashed_password=hash_password(payload.password),
        )
        return self.repository.create(user)

    def authenticate(self, email: str, password: str) -> User:
        user = self.repository.get_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        return user

    def update(self, user: User, payload: UserUpdate) -> User:
        if payload.email is not None:
            user.email = str(payload.email)
        if payload.username is not None:
            user.username = payload.username
        if payload.password is not None:
            user.hashed_password = hash_password(payload.password)
        return self.repository.update(user)
