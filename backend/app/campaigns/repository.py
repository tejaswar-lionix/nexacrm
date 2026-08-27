"""Repository for campaigns."""
from typing import List, Optional, Tuple
from uuid import UUID
from sqlalchemy import func, select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.campaigns.models import Campaigns


class CampaignsRepository:
    async def get_by_id(self, db: AsyncSession, item_id: UUID, org_id: UUID) -> Optional[Campaigns]:
        result = await db.execute(select(Campaigns).where(
            and_(Campaigns.id == item_id, Campaigns.organization_id == org_id, Campaigns.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20) -> Tuple[List[Campaigns], int]:
        base = and_(Campaigns.organization_id == org_id, Campaigns.is_deleted == False)
        total = (await db.execute(select(func.count()).select_from(Campaigns).where(base))).scalar() or 0
        result = await db.execute(select(Campaigns).where(base).order_by(Campaigns.created_at.desc()).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, item: Campaigns) -> Campaigns:
        db.add(item); await db.flush(); await db.refresh(item); return item

    async def update(self, db: AsyncSession, item: Campaigns, data: dict) -> Campaigns:
        for k, v in data.items():
            if v is not None and hasattr(item, k): setattr(item, k, v)
        await db.flush(); await db.refresh(item); return item


campaigns_repository = CampaignsRepository()
