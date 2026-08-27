"""Organization repository."""
from typing import Optional
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.organizations.models import Organization, OrganizationMember


class OrganizationRepository:
    async def get_by_id(self, db: AsyncSession, org_id: UUID) -> Optional[Organization]:
        result = await db.execute(select(Organization).where(Organization.id == org_id))
        return result.scalar_one_or_none()

    async def get_by_slug(self, db: AsyncSession, slug: str) -> Optional[Organization]:
        result = await db.execute(select(Organization).where(Organization.slug == slug))
        return result.scalar_one_or_none()

    async def create(self, db: AsyncSession, org: Organization) -> Organization:
        db.add(org)
        await db.flush()
        await db.refresh(org)
        return org

    async def update(self, db: AsyncSession, org: Organization, data: dict) -> Organization:
        for key, value in data.items():
            if value is not None and hasattr(org, key):
                setattr(org, key, value)
        await db.flush()
        await db.refresh(org)
        return org

    async def add_member(self, db: AsyncSession, member: OrganizationMember) -> OrganizationMember:
        db.add(member)
        await db.flush()
        return member


org_repository = OrganizationRepository()
