"""Service for analytics."""
from typing import List, Tuple
from uuid import UUID, uuid4
from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.analytics.models import Forecasts


class ForecastsService:
    async def create(self, db: AsyncSession, org_id: UUID, data: dict, user_id: UUID) -> Forecasts:
        item = Forecasts(id=uuid4(), organization_id=org_id, created_by=user_id, **data)
        db.add(item); await db.flush(); await db.refresh(item); return item

    async def get_multi(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20) -> Tuple[List[Forecasts], int]:
        base = and_(Forecasts.organization_id == org_id, Forecasts.is_deleted == False)
        total = (await db.execute(select(func.count()).select_from(Forecasts).where(base))).scalar() or 0
        result = await db.execute(select(Forecasts).where(base).order_by(Forecasts.created_at.desc()).offset(skip).limit(limit))
        return list(result.scalars().all()), total


analytics_service = ForecastsService()
