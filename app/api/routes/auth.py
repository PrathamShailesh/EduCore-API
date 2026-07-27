from fastapi import APIRouter

from app.auth.dependencies import DB
from app.auth.security import create_access_token
from app.schemas.auth import LoginRequest, TokenResponse, UserCreate, UserRead
from app.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/register", response_model=UserRead, status_code=201)
def register(data: UserCreate, db: DB): return AuthService(db).register(data)

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: DB):
    user = AuthService(db).authenticate(str(data.email), data.password)
    return TokenResponse(access_token=create_access_token(user.id, user.role.value))
