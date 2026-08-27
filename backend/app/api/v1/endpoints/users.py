"""User management endpoints."""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.dependencies import get_current_user
from app.security.rbac import require_permission
from app.security.permissions import Permission
from app.users.models import User
from app.users.service import user_service
from app.users.schemas import UserCreate, UserUpdate, UserResponse, UserListResponse
from app.api.v1.dependencies import PaginationParams
from app.core.responses import success_response, paginated_response

router = APIRouter()


@router.get("", summary="List Users")
async def list_users(
    p: PaginationParams = Depends(),
    search: Optional[str] = Query(None),
    role: Optional[str] = Query(None),
    is_active: Optional[bool] = Query(None),
    user: User = Depends(require_permission(Permission.USER_READ)),
    db: AsyncSession = Depends(get_db),
):
    items, total = await user_service.list_users(
        db, user.organization_id, skip=p.skip, limit=p.limit, search=search, role=role, is_active=is_active
    )
    data = [UserListResponse.model_validate(u).model_dump() for u in items]
    return paginated_response(data, total=total, page=p.page, page_size=p.page_size)


@router.post("", status_code=status.HTTP_201_CREATED, summary="Create User")
async def create_user(
    data: UserCreate,
    user: User = Depends(require_permission(Permission.USER_CREATE)),
    db: AsyncSession = Depends(get_db),
):
    new_user = await user_service.create_user(db, user.organization_id, data, created_by=user.id)
    return success_response(UserResponse.model_validate(new_user).model_dump())


@router.get("/{user_id}", summary="Get User Details")
async def get_user(
    user_id: UUID,
    user: User = Depends(require_permission(Permission.USER_READ)),
    db: AsyncSession = Depends(get_db),
):
    target = await user_service.get_user(db, user_id, user.organization_id)
    return success_response(UserResponse.model_validate(target).model_dump())


@router.patch("/{user_id}", summary="Update User")
async def update_user(
    user_id: UUID,
    data: UserUpdate,
    user: User = Depends(require_permission(Permission.USER_UPDATE)),
    db: AsyncSession = Depends(get_db),
):
    updated = await user_service.update_user(db, user_id, user.organization_id, data)
    return success_response(UserResponse.model_validate(updated).model_dump())


@router.delete("/{user_id}", summary="Deactivate User")
async def delete_user(
    user_id: UUID,
    user: User = Depends(require_permission(Permission.USER_DELETE)),
    db: AsyncSession = Depends(get_db),
):
    await user_service.delete_user(db, user_id, user.organization_id)
    return success_response({"message": "User deactivated successfully"})
