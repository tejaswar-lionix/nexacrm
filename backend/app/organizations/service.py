"""Organization service layer."""
from typing import Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError
from app.core.logging import get_logger
from app.organizations.models import Organization
from app.organizations.repository import org_repository
from app.organizations.schemas import OrganizationUpdate

logger = get_logger("organizations")


class OrganizationService:
    async def get_organization(self, db: AsyncSession, org_id: UUID) -> Organization:
        org = await org_repository.get_by_id(db, org_id)
        if not org:
            raise NotFoundError("Organization", org_id)
        return org

    async def update_organization(self, db: AsyncSession, org_id: UUID, data: OrganizationUpdate) -> Organization:
        org = await self.get_organization(db, org_id)
        update_data = data.model_dump(exclude_unset=True)
        return await org_repository.update(db, org, update_data)


org_service = OrganizationService()
