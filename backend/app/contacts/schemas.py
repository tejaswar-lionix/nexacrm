"""Contact Pydantic schemas."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel, Field


class ContactCreate(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: Optional[str] = None
    phone: Optional[str] = None
    mobile: Optional[str] = None
    job_title: Optional[str] = None
    department: Optional[str] = None
    linkedin_url: Optional[str] = None
    twitter_url: Optional[str] = None
    account_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[Dict[str, Any]] = None
    is_primary: bool = False


class ContactUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    mobile: Optional[str] = None
    job_title: Optional[str] = None
    department: Optional[str] = None
    linkedin_url: Optional[str] = None
    account_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    is_primary: Optional[bool] = None
    is_active: Optional[bool] = None


class ContactResponse(BaseModel):
    id: UUID
    organization_id: UUID
    first_name: str
    last_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    mobile: Optional[str] = None
    job_title: Optional[str] = None
    department: Optional[str] = None
    linkedin_url: Optional[str] = None
    account_id: Optional[UUID] = None
    owner_id: Optional[UUID] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    is_primary: bool
    is_active: bool
    last_activity_at: Optional[datetime] = None
    email_count: int
    call_count: int
    meeting_count: int
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}


class ContactListResponse(BaseModel):
    id: UUID
    first_name: str
    last_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    job_title: Optional[str] = None
    account_id: Optional[UUID] = None
    is_active: bool
    created_at: datetime
    model_config = {"from_attributes": True}


class ContactMerge(BaseModel):
    primary_id: UUID
    secondary_ids: List[UUID]
