"""Repository for emails."""
from typing import List, Optional, Tuple
from uuid import UUID
from sqlalchemy import func, select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.emails.models import Emails


class EmailsRepository:
    async def get_by_id(self, db: AsyncSession, item_id: UUID, org_id: UUID) -> Optional[Emails]:
        result = await db.execute(select(Emails).where(
            and_(Emails.id == item_id, Emails.organization_id == org_id, Emails.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20) -> Tuple[List[Emails], int]:
        base = and_(Emails.organization_id == org_id, Emails.is_deleted == False)
        total = (await db.execute(select(func.count()).select_from(Emails).where(base))).scalar() or 0
        result = await db.execute(select(Emails).where(base).order_by(Emails.created_at.desc()).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, item: Emails) -> Emails:
        db.add(item); await db.flush(); await db.refresh(item); return item

    async def update(self, db: AsyncSession, item: Emails, data: dict) -> Emails:
        for k, v in data.items():
            if v is not None and hasattr(item, k): setattr(item, k, v)
        await db.flush(); await db.refresh(item); return item


emails_repository = EmailsRepository()
