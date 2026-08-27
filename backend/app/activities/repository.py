"""Activity repository."""
from typing import List, Optional, Tuple
from uuid import UUID
from datetime import datetime, timezone
from sqlalchemy import func, select, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.activities.models import Activity


class ActivityRepository:
    async def get_by_id(self, db: AsyncSession, act_id: UUID, org_id: UUID) -> Optional[Activity]:
        result = await db.execute(select(Activity).where(and_(Activity.id == act_id, Activity.organization_id == org_id, Activity.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, *, skip: int = 0, limit: int = 20,
                        type: Optional[str] = None, lead_id: Optional[UUID] = None, contact_id: Optional[UUID] = None,
                        account_id: Optional[UUID] = None, deal_id: Optional[UUID] = None, owner_id: Optional[UUID] = None,
                        sort_by: str = "created_at", sort_order: str = "desc") -> Tuple[List[Activity], int]:
        base = and_(Activity.organization_id == org_id, Activity.is_deleted == False)
        query = select(Activity).where(base)
        count_q = select(func.count()).select_from(Activity).where(base)
        if type: query = query.where(Activity.type == type); count_q = count_q.where(Activity.type == type)
        if lead_id: query = query.where(Activity.lead_id == lead_id); count_q = count_q.where(Activity.lead_id == lead_id)
        if contact_id: query = query.where(Activity.contact_id == contact_id); count_q = count_q.where(Activity.contact_id == contact_id)
        if account_id: query = query.where(Activity.account_id == account_id); count_q = count_q.where(Activity.account_id == account_id)
        if deal_id: query = query.where(Activity.deal_id == deal_id); count_q = count_q.where(Activity.deal_id == deal_id)
        if owner_id: query = query.where(Activity.owner_id == owner_id); count_q = count_q.where(Activity.owner_id == owner_id)
        total = (await db.execute(count_q)).scalar() or 0
        order_col = getattr(Activity, sort_by, Activity.created_at)
        order = order_col.desc() if sort_order == "desc" else order_col.asc()
        result = await db.execute(query.order_by(order).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, activity: Activity) -> Activity:
        db.add(activity); await db.flush(); await db.refresh(activity); return activity

    async def update(self, db: AsyncSession, activity: Activity, data: dict) -> Activity:
        for k, v in data.items():
            if v is not None and hasattr(activity, k): setattr(activity, k, v)
        activity.updated_at = datetime.now(timezone.utc)
        await db.flush(); await db.refresh(activity); return activity

    async def get_timeline(self, db: AsyncSession, org_id: UUID, *, lead_id: Optional[UUID] = None,
                           contact_id: Optional[UUID] = None, account_id: Optional[UUID] = None,
                           deal_id: Optional[UUID] = None, limit: int = 50) -> List[Activity]:
        query = select(Activity).where(and_(Activity.organization_id == org_id, Activity.is_deleted == False))
        if lead_id: query = query.where(Activity.lead_id == lead_id)
        if contact_id: query = query.where(Activity.contact_id == contact_id)
        if account_id: query = query.where(Activity.account_id == account_id)
        if deal_id: query = query.where(Activity.deal_id == deal_id)
        result = await db.execute(query.order_by(Activity.created_at.desc()).limit(limit))
        return list(result.scalars().all())


activity_repository = ActivityRepository()
