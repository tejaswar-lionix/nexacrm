"""Lead repository for database operations."""
from typing import List, Optional, Tuple
from uuid import UUID
from datetime import datetime, timezone
from sqlalchemy import func, select, and_, or_, update
from sqlalchemy.ext.asyncio import AsyncSession
from app.leads.models import Lead


class LeadRepository:
    async def get_by_id(self, db: AsyncSession, lead_id: UUID, org_id: UUID) -> Optional[Lead]:
        result = await db.execute(select(Lead).where(and_(Lead.id == lead_id, Lead.organization_id == org_id, Lead.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(
        self, db: AsyncSession, org_id: UUID, *, skip: int = 0, limit: int = 20,
        search: Optional[str] = None, status: Optional[str] = None, source: Optional[str] = None,
        priority: Optional[str] = None, owner_id: Optional[UUID] = None,
        is_converted: Optional[bool] = None, sort_by: str = "created_at", sort_order: str = "desc"
    ) -> Tuple[List[Lead], int]:
        base = and_(Lead.organization_id == org_id, Lead.is_deleted == False)
        query = select(Lead).where(base)
        count_q = select(func.count()).select_from(Lead).where(base)

        if search:
            s = f"%{search}%"
            sf = or_(Lead.first_name.ilike(s), Lead.last_name.ilike(s), Lead.email.ilike(s), Lead.company_name.ilike(s))
            query = query.where(sf)
            count_q = count_q.where(sf)
        if status:
            query = query.where(Lead.status == status)
            count_q = count_q.where(Lead.status == status)
        if source:
            query = query.where(Lead.source == source)
            count_q = count_q.where(Lead.source == source)
        if priority:
            query = query.where(Lead.priority == priority)
            count_q = count_q.where(Lead.priority == priority)
        if owner_id:
            query = query.where(Lead.owner_id == owner_id)
            count_q = count_q.where(Lead.owner_id == owner_id)
        if is_converted is not None:
            query = query.where(Lead.is_converted == is_converted)
            count_q = count_q.where(Lead.is_converted == is_converted)

        total = (await db.execute(count_q)).scalar() or 0
        order_col = getattr(Lead, sort_by, Lead.created_at)
        order = order_col.desc() if sort_order == "desc" else order_col.asc()
        result = await db.execute(query.order_by(order).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, lead: Lead) -> Lead:
        db.add(lead)
        await db.flush()
        await db.refresh(lead)
        return lead

    async def update(self, db: AsyncSession, lead: Lead, data: dict) -> Lead:
        for k, v in data.items():
            if v is not None and hasattr(lead, k):
                setattr(lead, k, v)
        lead.updated_at = datetime.now(timezone.utc)
        await db.flush()
        await db.refresh(lead)
        return lead

    async def soft_delete(self, db: AsyncSession, lead: Lead, user_id: UUID) -> None:
        lead.is_deleted = True
        lead.deleted_at = datetime.now(timezone.utc)
        lead.deleted_by = user_id
        await db.flush()

    async def bulk_update(self, db: AsyncSession, org_id: UUID, lead_ids: List[UUID], data: dict) -> int:
        stmt = update(Lead).where(and_(Lead.id.in_(lead_ids), Lead.organization_id == org_id)).values(**data)
        result = await db.execute(stmt)
        return result.rowcount

    async def count_by_status(self, db: AsyncSession, org_id: UUID) -> dict:
        result = await db.execute(
            select(Lead.status, func.count()).where(and_(Lead.organization_id == org_id, Lead.is_deleted == False)).group_by(Lead.status)
        )
        return {row[0]: row[1] for row in result.all()}

    async def find_duplicates(self, db: AsyncSession, org_id: UUID, email: Optional[str] = None, phone: Optional[str] = None, company: Optional[str] = None) -> List[Lead]:
        filters = [Lead.organization_id == org_id, Lead.is_deleted == False]
        conditions = []
        if email:
            conditions.append(Lead.email == email)
        if phone:
            conditions.append(Lead.phone == phone)
        if company:
            conditions.append(Lead.company_name.ilike(f"%{company}%"))
        if not conditions:
            return []
        query = select(Lead).where(and_(*filters, or_(*conditions)))
        result = await db.execute(query)
        return list(result.scalars().all())


lead_repository = LeadRepository()
