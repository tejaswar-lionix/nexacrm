"""Account Pydantic schemas."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel, Field


class AccountCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    domain: Optional[str] = None
    website: Optional[str] = None
    industry: Optional[str] = None
    size: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    annual_revenue: Optional[float] = None
    employee_count: Optional[int] = None
    currency: str = "INR"
    owner_id: Optional[UUID] = None
    team_id: Optional[UUID] = None
    parent_account_id: Optional[UUID] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[Dict[str, Any]] = None


class AccountUpdate(BaseModel):
    name: Optional[str] = None
    domain: Optional[str] = None
    website: Optional[str] = None
    industry: Optional[str] = None
    size: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    annual_revenue: Optional[float] = None
    employee_count: Optional[int] = None
    owner_id: Optional[UUID] = None
    team_id: Optional[UUID] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[Dict[str, Any]] = None
    is_active: Optional[bool] = None


class AccountResponse(BaseModel):
    id: UUID
    organization_id: UUID
    name: str
    domain: Optional[str] = None
    website: Optional[str] = None
    industry: Optional[str] = None
    size: Optional[str] = None
    type: Optional[str] = None
    description: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    phone: Optional[str] = None
    annual_revenue: Optional[float] = None
    employee_count: Optional[int] = None
    currency: str
    owner_id: Optional[UUID] = None
    team_id: Optional[UUID] = None
    health_score: int
    health_level: str
    tags: Optional[List[str]] = None
    is_active: bool
    last_activity_at: Optional[datetime] = None
    total_deal_value: float
    won_deal_value: float
    open_deal_count: int
    won_deal_count: int
    open_ticket_count: int
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}


class AccountListResponse(BaseModel):
    id: UUID
    name: str
    industry: Optional[str] = None
    type: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    health_score: int
    health_level: str
    owner_id: Optional[UUID] = None
    open_deal_count: int
    total_deal_value: float
    created_at: datetime
    model_config = {"from_attributes": True}
