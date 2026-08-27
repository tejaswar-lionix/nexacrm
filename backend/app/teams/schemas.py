"""Team Pydantic schemas."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel, Field


class TeamCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None
    manager_id: Optional[UUID] = None
    parent_team_id: Optional[UUID] = None
    department: Optional[str] = None


class TeamUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    manager_id: Optional[UUID] = None
    department: Optional[str] = None
    is_active: Optional[bool] = None


class TeamResponse(BaseModel):
    id: UUID
    organization_id: UUID
    name: str
    description: Optional[str] = None
    manager_id: Optional[UUID] = None
    parent_team_id: Optional[UUID] = None
    department: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}


class TeamMemberCreate(BaseModel):
    user_id: UUID
    role: str = "member"


class TeamMemberResponse(BaseModel):
    id: UUID
    team_id: UUID
    user_id: UUID
    role: str
    is_active: bool
    model_config = {"from_attributes": True}


class TerritoryCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None
    states: Optional[Dict[str, Any]] = None
    team_id: Optional[UUID] = None
    assignment_rules: Optional[Dict[str, Any]] = None


class TerritoryResponse(BaseModel):
    id: UUID
    organization_id: UUID
    name: str
    description: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None
    team_id: Optional[UUID] = None
    is_active: bool
    created_at: datetime
    model_config = {"from_attributes": True}
