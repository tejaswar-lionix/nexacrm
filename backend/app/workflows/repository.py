"""Repository for workflows."""
from typing import List, Optional, Tuple
from uuid import UUID
from sqlalchemy import func, select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.workflows.models import Workflows


class WorkflowsRepository:
    async def get_by_id(self, db: AsyncSession, item_id: UUID, org_id: UUID) -> Optional[Workflows]:
        result = await db.execute(select(Workflows).where(
            and_(Workflows.id == item_id, Workflows.organization_id == org_id, Workflows.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20) -> Tuple[List[Workflows], int]:
        base = and_(Workflows.organization_id == org_id, Workflows.is_deleted == False)
        total = (await db.execute(select(func.count()).select_from(Workflows).where(base))).scalar() or 0
        result = await db.execute(select(Workflows).where(base).order_by(Workflows.created_at.desc()).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, item: Workflows) -> Workflows:
        db.add(item); await db.flush(); await db.refresh(item); return item

    async def update(self, db: AsyncSession, item: Workflows, data: dict) -> Workflows:
        for k, v in data.items():
            if v is not None and hasattr(item, k): setattr(item, k, v)
        await db.flush(); await db.refresh(item); return item


workflows_repository = WorkflowsRepository()
