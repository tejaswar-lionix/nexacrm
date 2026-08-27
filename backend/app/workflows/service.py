"""Service for workflows."""
from typing import List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError
from app.workflows.models import Workflows
from app.workflows.repository import workflows_repository


class WorkflowsService:
    async def create(self, db: AsyncSession, org_id: UUID, data: dict, user_id: UUID) -> Workflows:
        item = Workflows(id=uuid4(), organization_id=org_id, created_by=user_id, **data)
        return await workflows_repository.create(db, item)

    async def get(self, db: AsyncSession, item_id: UUID, org_id: UUID) -> Workflows:
        item = await workflows_repository.get_by_id(db, item_id, org_id)
        if not item: raise NotFoundError("Workflows", item_id)
        return item

    async def list(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20) -> Tuple[List[Workflows], int]:
        return await workflows_repository.get_multi(db, org_id, skip=skip, limit=limit)

    async def update(self, db: AsyncSession, item_id: UUID, org_id: UUID, data: dict, user_id: UUID) -> Workflows:
        item = await self.get(db, item_id, org_id)
        data["updated_by"] = user_id
        return await workflows_repository.update(db, item, data)

    async def delete(self, db: AsyncSession, item_id: UUID, org_id: UUID, user_id: UUID) -> None:
        item = await self.get(db, item_id, org_id)
        from datetime import datetime, timezone
        item.is_deleted = True; item.deleted_at = datetime.now(timezone.utc); item.deleted_by = user_id
        await db.flush()


workflows_service = WorkflowsService()
