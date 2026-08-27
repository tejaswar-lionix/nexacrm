"""Authentication request/response schemas."""
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, field_validator
from app.core.config import settings


class LoginRequest(BaseModel):
    email: str = Field(..., description="User email address")
    password: str = Field(..., min_length=1, description="User password")


class RegisterRequest(BaseModel):
    email: str = Field(..., description="User email address")
    password: str = Field(..., min_length=settings.PASSWORD_MIN_LENGTH, description="User password")
    full_name: str = Field(..., min_length=2, max_length=100, description="Full name")
    organization_name: str = Field(..., min_length=2, max_length=200, description="Organization name")


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class RefreshRequest(BaseModel):
    refresh_token: str


class PasswordResetRequest(BaseModel):
    email: str


class PasswordResetConfirm(BaseModel):
    token: str
    new_password: str = Field(..., min_length=settings.PASSWORD_MIN_LENGTH)


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=settings.PASSWORD_MIN_LENGTH)
