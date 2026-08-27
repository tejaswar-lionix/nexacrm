"""Schemas for campaigns."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel


class CampaignsCreate(BaseModel):
    pass  # Filled by endpoint-specific fields


class CampaignsUpdate(BaseModel):
    pass


class CampaignsResponse(BaseModel):
    id: UUID
    organization_id: UUID
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
