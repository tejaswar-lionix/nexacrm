"""User Pydantic schemas."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    email: str
    full_name: str = Field(..., min_length=2, max_length=100)
    phone: Optional[str] = None
    role: str = "sales_rep"
    title: Optional[str] = None
    department: Optional[str] = None
    timezone: str = "Asia/Kolkata"
    locale: str = "en"


class UserCreate(UserBase):
    password: str = Field(..., min_length=8)


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    title: Optional[str] = None
    department: Optional[str] = None
    timezone: Optional[str] = None
    locale: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    notification_settings: Optional[Dict[str, Any]] = None
    preferences: Optional[Dict[str, Any]] = None


class UserResponse(BaseModel):
    id: UUID
    organization_id: UUID
    email: str
    full_name: str
    phone: Optional[str] = None
    avatar_url: Optional[str] = None
    role: str
    title: Optional[str] = None
    department: Optional[str] = None
    timezone: str
    locale: str
    is_active: bool
    is_verified: bool
    last_login_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class UserListResponse(BaseModel):
    id: UUID
    email: str
    full_name: str
    role: str
    title: Optional[str] = None
    department: Optional[str] = None
    is_active: bool
    last_login_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
