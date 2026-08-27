"""Lead Pydantic schemas."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel, Field


class LeadCreate(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: Optional[str] = None
    phone: Optional[str] = None
    mobile: Optional[str] = None
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    department: Optional[str] = None
    industry: Optional[str] = None
    website: Optional[str] = None
    linkedin_url: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    address: Optional[str] = None
    source: Optional[str] = None
    priority: str = "medium"
    owner_id: Optional[UUID] = None
    team_id: Optional[UUID] = None
    annual_revenue: Optional[float] = None
    employee_count: Optional[int] = None
    budget: Optional[float] = None
    currency: str = "INR"
    description: Optional[str] = None
    notes: Optional[str] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[Dict[str, Any]] = None


class LeadUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    mobile: Optional[str] = None
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    department: Optional[str] = None
    industry: Optional[str] = None
    website: Optional[str] = None
    linkedin_url: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    status: Optional[str] = None
    source: Optional[str] = None
    priority: Optional[str] = None
    owner_id: Optional[UUID] = None
    team_id: Optional[UUID] = None
    annual_revenue: Optional[float] = None
    employee_count: Optional[int] = None
    budget: Optional[float] = None
    description: Optional[str] = None
    notes: Optional[str] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[Dict[str, Any]] = None
    next_follow_up_at: Optional[datetime] = None


class LeadResponse(BaseModel):
    id: UUID
    organization_id: UUID
    first_name: str
    last_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    mobile: Optional[str] = None
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    department: Optional[str] = None
    industry: Optional[str] = None
    website: Optional[str] = None
    linkedin_url: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    status: str
    source: Optional[str] = None
    priority: str
    score: int
    score_factors: Optional[Dict[str, Any]] = None
    owner_id: Optional[UUID] = None
    team_id: Optional[UUID] = None
    annual_revenue: Optional[float] = None
    employee_count: Optional[int] = None
    budget: Optional[float] = None
    currency: str
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    custom_fields: Optional[Dict[str, Any]] = None
    is_converted: bool
    last_activity_at: Optional[datetime] = None
    last_contacted_at: Optional[datetime] = None
    next_follow_up_at: Optional[datetime] = None
    email_count: int
    call_count: int
    meeting_count: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class LeadListResponse(BaseModel):
    id: UUID
    first_name: str
    last_name: str
    email: Optional[str] = None
    company_name: Optional[str] = None
    status: str
    source: Optional[str] = None
    priority: str
    score: int
    owner_id: Optional[UUID] = None
    is_converted: bool
    last_activity_at: Optional[datetime] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class LeadBulkAssign(BaseModel):
    lead_ids: List[UUID]
    owner_id: UUID


class LeadBulkUpdate(BaseModel):
    lead_ids: List[UUID]
    status: Optional[str] = None
    priority: Optional[str] = None
    owner_id: Optional[UUID] = None
    tags: Optional[List[str]] = None


class LeadConvert(BaseModel):
    create_contact: bool = True
    create_account: bool = True
    create_deal: bool = False
    deal_name: Optional[str] = None
    deal_amount: Optional[float] = None
    deal_pipeline_id: Optional[UUID] = None
    deal_stage: Optional[str] = None


class LeadImportResult(BaseModel):
    imported: int = 0
    skipped: int = 0
    duplicates: int = 0
    errors: int = 0
    error_details: List[Dict[str, Any]] = []
