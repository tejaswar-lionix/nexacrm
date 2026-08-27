"""Schemas for documents."""
from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel


class DocumentsCreate(BaseModel):
    pass  # Filled by endpoint-specific fields


class DocumentsUpdate(BaseModel):
    pass


class DocumentsResponse(BaseModel):
    id: UUID
    organization_id: UUID
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
