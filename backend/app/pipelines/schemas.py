"""Pipeline schemas."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel, Field


class PipelineStageCreate(BaseModel):
    name: str = Field(..., max_length=100)
    key: str = Field(..., max_length=50)
    order: int
    probability: int = 0
    expected_duration_days: Optional[int] = None
    required_fields: Optional[List[str]] = None
    validation_rules: Optional[Dict[str, Any]] = None
    automation_triggers: Optional[List[Dict[str, Any]]] = None
    color: Optional[str] = None
    is_won: bool = False
    is_lost: bool = False


class PipelineCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    is_default: bool = False
    stages: Optional[List[PipelineStageCreate]] = None


class PipelineUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_default: Optional[bool] = None
    is_active: Optional[bool] = None


class PipelineStageResponse(BaseModel):
    id: UUID
    pipeline_id: UUID
    name: str
    key: str
    order: int
    probability: int
    expected_duration_days: Optional[int] = None
    required_fields: Optional[List[str]] = None
    color: Optional[str] = None
    is_won: bool
    is_lost: bool
    is_active: bool
    model_config = {"from_attributes": True}


class PipelineResponse(BaseModel):
    id: UUID
    organization_id: UUID
    name: str
    description: Optional[str] = None
    is_default: bool
    is_active: bool
    created_at: datetime
    model_config = {"from_attributes": True}
