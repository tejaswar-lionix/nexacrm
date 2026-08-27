"""Repository for documents."""
from typing import List, Optional, Tuple
from uuid import UUID
from sqlalchemy import func, select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.documents.models import Documents


class DocumentsRepository:
    async def get_by_id(self, db: AsyncSession, item_id: UUID, org_id: UUID) -> Optional[Documents]:
        result = await db.execute(select(Documents).where(
            and_(Documents.id == item_id, Documents.organization_id == org_id, Documents.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20) -> Tuple[List[Documents], int]:
        base = and_(Documents.organization_id == org_id, Documents.is_deleted == False)
        total = (await db.execute(select(func.count()).select_from(Documents).where(base))).scalar() or 0
        result = await db.execute(select(Documents).where(base).order_by(Documents.created_at.desc()).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, item: Documents) -> Documents:
        db.add(item); await db.flush(); await db.refresh(item); return item

    async def update(self, db: AsyncSession, item: Documents, data: dict) -> Documents:
        for k, v in data.items():
            if v is not None and hasattr(item, k): setattr(item, k, v)
        await db.flush(); await db.refresh(item); return item


documents_repository = DocumentsRepository()
