"""Schemas for workflows."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel


class WorkflowsCreate(BaseModel):
    pass  # Filled by endpoint-specific fields


class WorkflowsUpdate(BaseModel):
    pass


class WorkflowsResponse(BaseModel):
    id: UUID
    organization_id: UUID
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
