"""Contact repository."""
from typing import List, Optional, Tuple
from uuid import UUID
from datetime import datetime, timezone
from sqlalchemy import func, select, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.contacts.models import Contact


class ContactRepository:
    async def get_by_id(self, db: AsyncSession, contact_id: UUID, org_id: UUID) -> Optional[Contact]:
        result = await db.execute(select(Contact).where(and_(Contact.id == contact_id, Contact.organization_id == org_id, Contact.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, *, skip: int = 0, limit: int = 20,
                        search: Optional[str] = None, account_id: Optional[UUID] = None, owner_id: Optional[UUID] = None,
                        sort_by: str = "created_at", sort_order: str = "desc") -> Tuple[List[Contact], int]:
        base = and_(Contact.organization_id == org_id, Contact.is_deleted == False)
        query = select(Contact).where(base)
        count_q = select(func.count()).select_from(Contact).where(base)
        if search:
            s = f"%{search}%"
            sf = or_(Contact.first_name.ilike(s), Contact.last_name.ilike(s), Contact.email.ilike(s))
            query = query.where(sf); count_q = count_q.where(sf)
        if account_id:
            query = query.where(Contact.account_id == account_id)
            count_q = count_q.where(Contact.account_id == account_id)
        if owner_id:
            query = query.where(Contact.owner_id == owner_id)
            count_q = count_q.where(Contact.owner_id == owner_id)
        total = (await db.execute(count_q)).scalar() or 0
        order_col = getattr(Contact, sort_by, Contact.created_at)
        order = order_col.desc() if sort_order == "desc" else order_col.asc()
        result = await db.execute(query.order_by(order).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, contact: Contact) -> Contact:
        db.add(contact); await db.flush(); await db.refresh(contact); return contact

    async def update(self, db: AsyncSession, contact: Contact, data: dict) -> Contact:
        for k, v in data.items():
            if v is not None and hasattr(contact, k):
                setattr(contact, k, v)
        contact.updated_at = datetime.now(timezone.utc)
        await db.flush(); await db.refresh(contact); return contact

    async def soft_delete(self, db: AsyncSession, contact: Contact, user_id: UUID) -> None:
        contact.is_deleted = True; contact.deleted_at = datetime.now(timezone.utc); contact.deleted_by = user_id
        await db.flush()

    async def find_duplicates(self, db: AsyncSession, org_id: UUID, email: Optional[str] = None, phone: Optional[str] = None) -> List[Contact]:
        filters = [Contact.organization_id == org_id, Contact.is_deleted == False]
        conds = []
        if email: conds.append(Contact.email == email)
        if phone: conds.append(or_(Contact.phone == phone, Contact.mobile == phone))
        if not conds: return []
        result = await db.execute(select(Contact).where(and_(*filters, or_(*conds))))
        return list(result.scalars().all())

    async def get_by_account(self, db: AsyncSession, account_id: UUID, org_id: UUID) -> List[Contact]:
        result = await db.execute(select(Contact).where(and_(Contact.account_id == account_id, Contact.organization_id == org_id, Contact.is_deleted == False)))
        return list(result.scalars().all())


contact_repository = ContactRepository()
