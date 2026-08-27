"""Activity schemas."""
from datetime import datetime
from typing import Any, Dict, Optional
from uuid import UUID
from pydantic import BaseModel, Field


class ActivityCreate(BaseModel):
    type: str
    subject: str = Field(..., max_length=300)
    description: Optional[str] = None
    status: str = "scheduled"
    priority: str = "medium"
    lead_id: Optional[UUID] = None
    contact_id: Optional[UUID] = None
    account_id: Optional[UUID] = None
    deal_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    duration_minutes: Optional[int] = None
    outcome: Optional[str] = None
    location: Optional[str] = None


class ActivityUpdate(BaseModel):
    subject: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    outcome: Optional[str] = None
    is_completed: Optional[bool] = None
    completed_at: Optional[datetime] = None


class ActivityResponse(BaseModel):
    id: UUID
    organization_id: UUID
    type: str
    subject: str
    description: Optional[str] = None
    status: str
    priority: str
    lead_id: Optional[UUID] = None
    contact_id: Optional[UUID] = None
    account_id: Optional[UUID] = None
    deal_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    duration_minutes: Optional[int] = None
    outcome: Optional[str] = None
    location: Optional[str] = None
    is_completed: bool
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
