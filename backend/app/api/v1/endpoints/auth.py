"""Authentication API endpoints."""
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.service import auth_service
from app.auth.schemas import (
    LoginRequest,
    RegisterRequest,
    RefreshRequest,
    ChangePasswordRequest,
    TokenResponse,
)
from app.auth.dependencies import get_current_user
from app.users.models import User
from app.core.responses import success_response

router = APIRouter()


@router.post("/register", status_code=status.HTTP_201_CREATED, summary="Register User & Org")
async def register(data: RegisterRequest, db: AsyncSession = Depends(get_db)):
    res = await auth_service.register(db, data)
    return success_response(res)


@router.post("/login", summary="User Login")
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):
    res = await auth_service.login(db, data)
    return success_response(res)


@router.post("/refresh", summary="Refresh Token")
async def refresh(data: RefreshRequest, db: AsyncSession = Depends(get_db)):
    res = await auth_service.refresh(db, data.refresh_token)
    return success_response(res)


@router.get("/me", summary="Get Current User Profile")
async def get_me(user: User = Depends(get_current_user)):
    res = await auth_service.get_profile(user)
    return success_response(res)


@router.post("/change-password", summary="Change Password")
async def change_password(
    data: ChangePasswordRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await auth_service.change_password(db, user, data.current_password, data.new_password)
    return success_response({"message": "Password updated successfully"})
