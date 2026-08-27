"""Deal repository."""
from typing import List, Optional, Tuple
from uuid import UUID
from datetime import datetime, timezone
from sqlalchemy import func, select, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.deals.models import Deal


class DealRepository:
    async def get_by_id(self, db: AsyncSession, deal_id: UUID, org_id: UUID) -> Optional[Deal]:
        result = await db.execute(select(Deal).where(and_(Deal.id == deal_id, Deal.organization_id == org_id, Deal.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, *, skip: int = 0, limit: int = 20,
                        search: Optional[str] = None, stage: Optional[str] = None, pipeline_id: Optional[UUID] = None,
                        owner_id: Optional[UUID] = None, account_id: Optional[UUID] = None,
                        is_closed: Optional[bool] = None, sort_by: str = "created_at", sort_order: str = "desc") -> Tuple[List[Deal], int]:
        base = and_(Deal.organization_id == org_id, Deal.is_deleted == False)
        query = select(Deal).where(base)
        count_q = select(func.count()).select_from(Deal).where(base)
        if search:
            s = f"%{search}%"; sf = or_(Deal.name.ilike(s))
            query = query.where(sf); count_q = count_q.where(sf)
        if stage:
            query = query.where(Deal.stage == stage); count_q = count_q.where(Deal.stage == stage)
        if pipeline_id:
            query = query.where(Deal.pipeline_id == pipeline_id); count_q = count_q.where(Deal.pipeline_id == pipeline_id)
        if owner_id:
            query = query.where(Deal.owner_id == owner_id); count_q = count_q.where(Deal.owner_id == owner_id)
        if account_id:
            query = query.where(Deal.account_id == account_id); count_q = count_q.where(Deal.account_id == account_id)
        if is_closed is not None:
            query = query.where(Deal.is_closed == is_closed); count_q = count_q.where(Deal.is_closed == is_closed)
        total = (await db.execute(count_q)).scalar() or 0
        order_col = getattr(Deal, sort_by, Deal.created_at)
        order = order_col.desc() if sort_order == "desc" else order_col.asc()
        result = await db.execute(query.order_by(order).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, deal: Deal) -> Deal:
        db.add(deal); await db.flush(); await db.refresh(deal); return deal

    async def update(self, db: AsyncSession, deal: Deal, data: dict) -> Deal:
        for k, v in data.items():
            if v is not None and hasattr(deal, k): setattr(deal, k, v)
        deal.updated_at = datetime.now(timezone.utc)
        await db.flush(); await db.refresh(deal); return deal

    async def soft_delete(self, db: AsyncSession, deal: Deal, user_id: UUID) -> None:
        deal.is_deleted = True; deal.deleted_at = datetime.now(timezone.utc); deal.deleted_by = user_id
        await db.flush()

    async def get_pipeline_summary(self, db: AsyncSession, org_id: UUID, pipeline_id: Optional[UUID] = None) -> List[dict]:
        query = select(Deal.stage, func.count(), func.sum(Deal.amount), func.avg(Deal.probability)).where(
            and_(Deal.organization_id == org_id, Deal.is_deleted == False, Deal.is_closed == False))
        if pipeline_id:
            query = query.where(Deal.pipeline_id == pipeline_id)
        query = query.group_by(Deal.stage)
        result = await db.execute(query)
        return [{"stage": r[0], "count": r[1], "total_amount": float(r[2] or 0), "avg_probability": float(r[3] or 0)} for r in result.all()]

    async def get_won_revenue(self, db: AsyncSession, org_id: UUID) -> float:
        result = await db.execute(select(func.sum(Deal.amount)).where(
            and_(Deal.organization_id == org_id, Deal.is_won == True, Deal.is_deleted == False)))
        return float(result.scalar() or 0)


deal_repository = DealRepository()
