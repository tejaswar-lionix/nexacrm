"""Service for audit."""
from typing import List, Tuple
from uuid import UUID, uuid4
from sqlalchemy import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.audit.models import AuditLogs


class AuditLogsService:
    async def create(self, db: AsyncSession, org_id: UUID, data: dict, user_id: UUID) -> AuditLogs:
        item = AuditLogs(id=uuid4(), organization_id=org_id, created_by=user_id, **data)
        db.add(item); await db.flush(); await db.refresh(item); return item

    async def get_multi(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20) -> Tuple[List[AuditLogs], int]:
        base = and_(AuditLogs.organization_id == org_id, AuditLogs.is_deleted == False)
        total = (await db.execute(select(func.count()).select_from(AuditLogs).where(base))).scalar() or 0
        result = await db.execute(select(AuditLogs).where(base).order_by(AuditLogs.created_at.desc()).offset(skip).limit(limit))
        return list(result.scalars().all()), total


audit_service = AuditLogsService()
