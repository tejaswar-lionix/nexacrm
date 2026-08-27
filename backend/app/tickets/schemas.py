"""Schemas for tickets."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel


class TicketsCreate(BaseModel):
    pass  # Filled by endpoint-specific fields


class TicketsUpdate(BaseModel):
    pass


class TicketsResponse(BaseModel):
    id: UUID
    organization_id: UUID
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
