from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.auth.security import hash_password, verify_password
from app.models.user import User
from app.repositories.users import UserRepository
from app.schemas.auth import UserCreate


class AuthService:
    def __init__(self, db: Session): self.users = UserRepository(db)
    def register(self, data: UserCreate) -> User:
        if self.users.by_email(str(data.email)):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email is already registered")
        return self.users.create(User(name=data.name, email=str(data.email), password_hash=hash_password(data.password), role=data.role))
    def authenticate(self, email: str, password: str) -> User:
        user = self.users.by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect email or password")
        return user
