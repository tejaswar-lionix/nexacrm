"""Account/Company management endpoints."""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.dependencies import get_current_user
from app.security.rbac import require_permission
from app.security.permissions import Permission
from app.users.models import User
from app.accounts.service import account_service
from app.accounts.schemas import (
    AccountCreate,
    AccountUpdate,
    AccountResponse,
    AccountListResponse,
)
from app.api.v1.dependencies import PaginationParams
from app.core.responses import success_response, paginated_response

router = APIRouter()


@router.get("", summary="List Accounts")
async def list_accounts(
    p: PaginationParams = Depends(),
    search: Optional[str] = Query(None),
    industry: Optional[str] = Query(None),
    type: Optional[str] = Query(None),
    owner_id: Optional[UUID] = Query(None),
    user: User = Depends(require_permission(Permission.ACCOUNT_READ)),
    db: AsyncSession = Depends(get_db),
):
    items, total = await account_service.list_accounts(
        db, user.organization_id, skip=p.skip, limit=p.limit, search=search, industry=industry, type=type, owner_id=owner_id
    )
    data = [AccountListResponse.model_validate(a).model_dump() for a in items]
    return paginated_response(data, total=total, page=p.page, page_size=p.page_size)


@router.post("", status_code=status.HTTP_201_CREATED, summary="Create Account")
async def create_account(
    data: AccountCreate,
    user: User = Depends(require_permission(Permission.ACCOUNT_CREATE)),
    db: AsyncSession = Depends(get_db),
):
    account = await account_service.create_account(db, user.organization_id, data, user.id)
    return success_response(AccountResponse.model_validate(account).model_dump())


@router.get("/{account_id}", summary="Get Account (Customer 360)")
async def get_account(
    account_id: UUID,
    user: User = Depends(require_permission(Permission.ACCOUNT_READ)),
    db: AsyncSession = Depends(get_db),
):
    account = await account_service.get_account(db, account_id, user.organization_id)
    return success_response(AccountResponse.model_validate(account).model_dump())


@router.patch("/{account_id}", summary="Update Account")
async def update_account(
    account_id: UUID,
    data: AccountUpdate,
    user: User = Depends(require_permission(Permission.ACCOUNT_UPDATE)),
    db: AsyncSession = Depends(get_db),
):
    account = await account_service.update_account(db, account_id, user.organization_id, data, user.id)
    return success_response(AccountResponse.model_validate(account).model_dump())


@router.delete("/{account_id}", summary="Delete Account")
async def delete_account(
    account_id: UUID,
    user: User = Depends(require_permission(Permission.ACCOUNT_DELETE)),
    db: AsyncSession = Depends(get_db),
):
    await account_service.delete_account(db, account_id, user.organization_id, user.id)
    return success_response({"message": "Account deleted successfully"})


@router.post("/{account_id}/health-score", summary="Recalculate Customer Health Score")
async def calculate_health(
    account_id: UUID,
    user: User = Depends(require_permission(Permission.ACCOUNT_READ)),
    db: AsyncSession = Depends(get_db),
):
    score_info = await account_service.calculate_health_score(db, account_id, user.organization_id)
    return success_response(score_info)
