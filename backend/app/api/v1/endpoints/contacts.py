"""Contact management endpoints."""
from typing import Optional
from uuid import UUID
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.dependencies import get_current_user
from app.security.rbac import require_permission
from app.security.permissions import Permission
from app.users.models import User
from app.contacts.service import contact_service
from app.contacts.schemas import (
    ContactCreate,
    ContactUpdate,
    ContactResponse,
    ContactListResponse,
    ContactMerge,
)
from app.api.v1.dependencies import PaginationParams
from app.core.responses import success_response, paginated_response

router = APIRouter()


@router.get("", summary="List Contacts")
async def list_contacts(
    p: PaginationParams = Depends(),
    search: Optional[str] = Query(None),
    account_id: Optional[UUID] = Query(None),
    owner_id: Optional[UUID] = Query(None),
    user: User = Depends(require_permission(Permission.CONTACT_READ)),
    db: AsyncSession = Depends(get_db),
):
    items, total = await contact_service.list_contacts(
        db, user.organization_id, skip=p.skip, limit=p.limit, search=search, account_id=account_id, owner_id=owner_id
    )
    data = [ContactListResponse.model_validate(c).model_dump() for c in items]
    return paginated_response(data, total=total, page=p.page, page_size=p.page_size)


@router.post("", status_code=status.HTTP_201_CREATED, summary="Create Contact")
async def create_contact(
    data: ContactCreate,
    user: User = Depends(require_permission(Permission.CONTACT_CREATE)),
    db: AsyncSession = Depends(get_db),
):
    contact = await contact_service.create_contact(db, user.organization_id, data, user.id)
    return success_response(ContactResponse.model_validate(contact).model_dump())


@router.get("/{contact_id}", summary="Get Contact Details")
async def get_contact(
    contact_id: UUID,
    user: User = Depends(require_permission(Permission.CONTACT_READ)),
    db: AsyncSession = Depends(get_db),
):
    contact = await contact_service.get_contact(db, contact_id, user.organization_id)
    return success_response(ContactResponse.model_validate(contact).model_dump())


@router.patch("/{contact_id}", summary="Update Contact")
async def update_contact(
    contact_id: UUID,
    data: ContactUpdate,
    user: User = Depends(require_permission(Permission.CONTACT_UPDATE)),
    db: AsyncSession = Depends(get_db),
):
    contact = await contact_service.update_contact(db, contact_id, user.organization_id, data, user.id)
    return success_response(ContactResponse.model_validate(contact).model_dump())


@router.delete("/{contact_id}", summary="Delete Contact")
async def delete_contact(
    contact_id: UUID,
    user: User = Depends(require_permission(Permission.CONTACT_DELETE)),
    db: AsyncSession = Depends(get_db),
):
    await contact_service.delete_contact(db, contact_id, user.organization_id, user.id)
    return success_response({"message": "Contact deleted successfully"})


@router.post("/merge", summary="Merge Duplicate Contacts")
async def merge_contacts(
    data: ContactMerge,
    user: User = Depends(require_permission(Permission.CONTACT_MERGE)),
    db: AsyncSession = Depends(get_db),
):
    merged = await contact_service.merge_contacts(db, user.organization_id, data.primary_id, data.secondary_ids, user.id)
    return success_response(ContactResponse.model_validate(merged).model_dump())
