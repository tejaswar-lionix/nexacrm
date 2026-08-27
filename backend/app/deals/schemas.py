"""Deal Pydantic schemas."""
from datetime import datetime, date
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel, Field


class DealCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    amount: float = 0.0
    currency: str = "INR"
    probability: int = 0
    pipeline_id: Optional[UUID] = None
    stage: str = "new_lead"
    expected_close_date: Optional[date] = None
    account_id: Optional[UUID] = None
    primary_contact_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    team_id: Optional[UUID] = None
    source_lead_id: Optional[UUID] = None
    products: Optional[List[Dict[str, Any]]] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[Dict[str, Any]] = None
    notes: Optional[str] = None


class DealUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    amount: Optional[float] = None
    currency: Optional[str] = None
    probability: Optional[int] = None
    stage: Optional[str] = None
    expected_close_date: Optional[date] = None
    account_id: Optional[UUID] = None
    primary_contact_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    loss_reason: Optional[str] = None
    loss_notes: Optional[str] = None
    competitor: Optional[str] = None
    products: Optional[List[Dict[str, Any]]] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[Dict[str, Any]] = None
    notes: Optional[str] = None
    next_follow_up_at: Optional[datetime] = None


class DealResponse(BaseModel):
    id: UUID
    organization_id: UUID
    name: str
    description: Optional[str] = None
    amount: float
    currency: str
    probability: int
    weighted_amount: float
    pipeline_id: Optional[UUID] = None
    stage: str
    stage_entered_at: Optional[datetime] = None
    stage_duration_days: int
    expected_close_date: Optional[date] = None
    actual_close_date: Optional[date] = None
    account_id: Optional[UUID] = None
    primary_contact_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    team_id: Optional[UUID] = None
    is_won: bool
    is_lost: bool
    is_closed: bool
    loss_reason: Optional[str] = None
    competitor: Optional[str] = None
    risk_level: str
    risk_score: int
    risk_factors: Optional[Dict[str, Any]] = None
    products: Optional[List[Dict[str, Any]]] = None
    tags: Optional[List[str]] = None
    last_activity_at: Optional[datetime] = None
    email_count: int
    call_count: int
    meeting_count: int
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}


class DealListResponse(BaseModel):
    id: UUID
    name: str
    amount: float
    currency: str
    stage: str
    probability: int
    expected_close_date: Optional[date] = None
    account_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    risk_level: str
    is_won: bool
    is_lost: bool
    created_at: datetime
    model_config = {"from_attributes": True}


class DealStageChange(BaseModel):
    stage: str
    probability: Optional[int] = None
