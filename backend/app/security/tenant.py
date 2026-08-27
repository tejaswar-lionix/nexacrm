"""Tenant isolation utilities."""
from typing import Any, TypeVar, Optional
from uuid import UUID
from sqlalchemy import Select
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import TenantIsolationError
from app.core.logging import get_logger

logger = get_logger("tenant")

T = TypeVar("T")


def apply_tenant_filter(query: Select, model: Any, organization_id: UUID) -> Select:
    """Apply tenant isolation filter to a SQLAlchemy query."""
    if not hasattr(model, "organization_id"):
        raise TenantIsolationError(f"Model {model.__name__} does not support tenant isolation")
    return query.where(model.organization_id == organization_id)


def validate_tenant_access(record: Any, organization_id: UUID) -> None:
    """Validate that a record belongs to the specified organization."""
    if hasattr(record, "organization_id"):
        if record.organization_id != organization_id:
            logger.warning(
                "Tenant isolation violation: record org=%s, requested org=%s",
                record.organization_id, organization_id,
            )
            raise TenantIsolationError("Access denied: this record belongs to a different organization")


def ensure_tenant_scope(organization_id: Optional[UUID]) -> UUID:
    """Ensure organization_id is provided for tenant-scoped operations."""
    if organization_id is None:
        raise TenantIsolationError("Organization context is required for this operation")
    return organization_id
