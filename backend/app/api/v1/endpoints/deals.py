"""Deal management & sales pipeline endpoints."""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.dependencies import get_current_user
from app.security.rbac import require_permission
from app.security.permissions import Permission
from app.users.models import User
from app.deals.service import deal_service
from app.deals.schemas import (
    DealCreate,
    DealUpdate,
    DealResponse,
    DealListResponse,
    DealStageChange,
)
from app.api.v1.dependencies import PaginationParams, SortingParams
from app.core.responses import success_response, paginated_response

router = APIRouter()


@router.get("", summary="List Deals")
async def list_deals(
    p: PaginationParams = Depends(),
    s: SortingParams = Depends(),
    search: Optional[str] = Query(None),
    stage: Optional[str] = Query(None),
    pipeline_id: Optional[UUID] = Query(None),
    owner_id: Optional[UUID] = Query(None),
    account_id: Optional[UUID] = Query(None),
    is_closed: Optional[bool] = Query(None),
    user: User = Depends(require_permission(Permission.DEAL_READ)),
    db: AsyncSession = Depends(get_db),
):
    items, total = await deal_service.list_deals(
        db, user.organization_id, skip=p.skip, limit=p.limit, search=search, stage=stage,
        pipeline_id=pipeline_id, owner_id=owner_id, account_id=account_id, is_closed=is_closed
    )
    data = [DealListResponse.model_validate(d).model_dump() for d in items]
    return paginated_response(data, total=total, page=p.page, page_size=p.page_size)


@router.post("", status_code=status.HTTP_201_CREATED, summary="Create Deal")
async def create_deal(
    data: DealCreate,
    user: User = Depends(require_permission(Permission.DEAL_CREATE)),
    db: AsyncSession = Depends(get_db),
):
    deal = await deal_service.create_deal(db, user.organization_id, data, user.id)
    return success_response(DealResponse.model_validate(deal).model_dump())


@router.get("/summary", summary="Get Pipeline Summary by Stage")
async def get_summary(
    pipeline_id: Optional[UUID] = Query(None),
    user: User = Depends(require_permission(Permission.DEAL_READ)),
    db: AsyncSession = Depends(get_db),
):
    summary = await deal_service.get_pipeline_summary(db, user.organization_id, pipeline_id)
    return success_response(summary)


@router.get("/{deal_id}", summary="Get Deal Details")
async def get_deal(
    deal_id: UUID,
    user: User = Depends(require_permission(Permission.DEAL_READ)),
    db: AsyncSession = Depends(get_db),
):
    deal = await deal_service.get_deal(db, deal_id, user.organization_id)
    return success_response(DealResponse.model_validate(deal).model_dump())


@router.patch("/{deal_id}", summary="Update Deal")
async def update_deal(
    deal_id: UUID,
    data: DealUpdate,
    user: User = Depends(require_permission(Permission.DEAL_UPDATE)),
    db: AsyncSession = Depends(get_db),
):
    deal = await deal_service.update_deal(db, deal_id, user.organization_id, data, user.id)
    return success_response(DealResponse.model_validate(deal).model_dump())


@router.post("/{deal_id}/stage", summary="Change Deal Stage (Kanban Drag & Drop)")
async def change_stage(
    deal_id: UUID,
    data: DealStageChange,
    user: User = Depends(require_permission(Permission.DEAL_UPDATE)),
    db: AsyncSession = Depends(get_db),
):
    deal = await deal_service.change_stage(db, deal_id, user.organization_id, data, user.id)
    return success_response(DealResponse.model_validate(deal).model_dump())


@router.delete("/{deal_id}", summary="Delete Deal")
async def delete_deal(
    deal_id: UUID,
    user: User = Depends(require_permission(Permission.DEAL_DELETE)),
    db: AsyncSession = Depends(get_db),
):
    await deal_service.delete_deal(db, deal_id, user.organization_id, user.id)
    return success_response({"message": "Deal deleted successfully"})
