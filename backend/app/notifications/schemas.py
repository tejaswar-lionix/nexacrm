"""Schemas for notifications."""
from datetime import datetime
from typing import Any, Dict, Optional
from uuid import UUID
from pydantic import BaseModel


class NotificationsResponse(BaseModel):
    id: UUID
    created_at: datetime
    model_config = {"from_attributes": True}
