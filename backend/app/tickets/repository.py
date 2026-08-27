"""Repository for tickets."""
from typing import List, Optional, Tuple
from uuid import UUID
from sqlalchemy import func, select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.tickets.models import Tickets


class TicketsRepository:
    async def get_by_id(self, db: AsyncSession, item_id: UUID, org_id: UUID) -> Optional[Tickets]:
        result = await db.execute(select(Tickets).where(
            and_(Tickets.id == item_id, Tickets.organization_id == org_id, Tickets.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20) -> Tuple[List[Tickets], int]:
        base = and_(Tickets.organization_id == org_id, Tickets.is_deleted == False)
        total = (await db.execute(select(func.count()).select_from(Tickets).where(base))).scalar() or 0
        result = await db.execute(select(Tickets).where(base).order_by(Tickets.created_at.desc()).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, item: Tickets) -> Tickets:
        db.add(item); await db.flush(); await db.refresh(item); return item

    async def update(self, db: AsyncSession, item: Tickets, data: dict) -> Tickets:
        for k, v in data.items():
            if v is not None and hasattr(item, k): setattr(item, k, v)
        await db.flush(); await db.refresh(item); return item


tickets_repository = TicketsRepository()
