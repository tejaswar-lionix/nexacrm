"""Lead management endpoints."""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.dependencies import get_current_user
from app.security.rbac import require_permission
from app.security.permissions import Permission
from app.users.models import User
from app.leads.service import lead_service
from app.leads.schemas import (
    LeadCreate,
    LeadUpdate,
    LeadResponse,
    LeadListResponse,
    LeadBulkAssign,
    LeadBulkUpdate,
    LeadConvert,
)
from app.api.v1.dependencies import PaginationParams, SortingParams
from app.core.responses import success_response, paginated_response

router = APIRouter()


@router.get("", summary="List Leads")
async def list_leads(
    p: PaginationParams = Depends(),
    s: SortingParams = Depends(),
    search: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    source: Optional[str] = Query(None),
    priority: Optional[str] = Query(None),
    owner_id: Optional[UUID] = Query(None),
    is_converted: Optional[bool] = Query(None),
    user: User = Depends(require_permission(Permission.LEAD_READ)),
    db: AsyncSession = Depends(get_db),
):
    items, total = await lead_service.list_leads(
        db, user.organization_id, skip=p.skip, limit=p.limit, search=search,
        status=status, source=source, priority=priority, owner_id=owner_id,
        is_converted=is_converted, sort_by=s.sort_by, sort_order=s.sort_order
    )
    data = [LeadListResponse.model_validate(l).model_dump() for l in items]
    return paginated_response(data, total=total, page=p.page, page_size=p.page_size)


@router.post("", status_code=status.HTTP_201_CREATED, summary="Create Lead")
async def create_lead(
    data: LeadCreate,
    user: User = Depends(require_permission(Permission.LEAD_CREATE)),
    db: AsyncSession = Depends(get_db),
):
    lead = await lead_service.create_lead(db, user.organization_id, data, user.id)
    return success_response(LeadResponse.model_validate(lead).model_dump())


@router.get("/status-counts", summary="Get Lead Status Aggregates")
async def get_status_counts(
    user: User = Depends(require_permission(Permission.LEAD_READ)),
    db: AsyncSession = Depends(get_db),
):
    counts = await lead_service.get_status_counts(db, user.organization_id)
    return success_response(counts)


@router.get("/{lead_id}", summary="Get Lead Details")
async def get_lead(
    lead_id: UUID,
    user: User = Depends(require_permission(Permission.LEAD_READ)),
    db: AsyncSession = Depends(get_db),
):
    lead = await lead_service.get_lead(db, lead_id, user.organization_id)
    return success_response(LeadResponse.model_validate(lead).model_dump())


@router.patch("/{lead_id}", summary="Update Lead")
async def update_lead(
    lead_id: UUID,
    data: LeadUpdate,
    user: User = Depends(require_permission(Permission.LEAD_UPDATE)),
    db: AsyncSession = Depends(get_db),
):
    lead = await lead_service.update_lead(db, lead_id, user.organization_id, data, user.id)
    return success_response(LeadResponse.model_validate(lead).model_dump())


@router.delete("/{lead_id}", summary="Delete Lead")
async def delete_lead(
    lead_id: UUID,
    user: User = Depends(require_permission(Permission.LEAD_DELETE)),
    db: AsyncSession = Depends(get_db),
):
    await lead_service.delete_lead(db, lead_id, user.organization_id, user.id)
    return success_response({"message": "Lead deleted successfully"})


@router.post("/{lead_id}/convert", summary="Convert Lead into Contact/Account/Deal")
async def convert_lead(
    lead_id: UUID,
    data: LeadConvert,
    user: User = Depends(require_permission(Permission.LEAD_CONVERT)),
    db: AsyncSession = Depends(get_db),
):
    result = await lead_service.convert_lead(db, lead_id, user.organization_id, data, user.id)
    return success_response(result)


@router.post("/bulk-assign", summary="Bulk Assign Leads")
async def bulk_assign(
    data: LeadBulkAssign,
    user: User = Depends(require_permission(Permission.LEAD_ASSIGN)),
    db: AsyncSession = Depends(get_db),
):
    count = await lead_service.bulk_assign(db, user.organization_id, data, user.id)
    return success_response({"updated_count": count})


@router.post("/bulk-update", summary="Bulk Update Leads")
async def bulk_update(
    data: LeadBulkUpdate,
    user: User = Depends(require_permission(Permission.LEAD_BULK)),
    db: AsyncSession = Depends(get_db),
):
    count = await lead_service.bulk_update(db, user.organization_id, data, user.id)
    return success_response({"updated_count": count})
