"""User repository for database operations."""
from typing import List, Optional, Tuple
from uuid import UUID
from sqlalchemy import func, select, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.users.models import User
from app.security.tenant import apply_tenant_filter


class UserRepository:
    async def get_by_id(self, db: AsyncSession, user_id: UUID, org_id: UUID) -> Optional[User]:
        query = select(User).where(and_(User.id == user_id, User.organization_id == org_id))
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def get_by_email(self, db: AsyncSession, email: str) -> Optional[User]:
        result = await db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def get_multi(
        self, db: AsyncSession, org_id: UUID, *, skip: int = 0, limit: int = 20,
        search: Optional[str] = None, role: Optional[str] = None, is_active: Optional[bool] = None
    ) -> Tuple[List[User], int]:
        query = select(User).where(User.organization_id == org_id)
        count_query = select(func.count()).select_from(User).where(User.organization_id == org_id)

        if search:
            search_filter = or_(User.full_name.ilike(f"%{search}%"), User.email.ilike(f"%{search}%"))
            query = query.where(search_filter)
            count_query = count_query.where(search_filter)
        if role:
            query = query.where(User.role == role)
            count_query = count_query.where(User.role == role)
        if is_active is not None:
            query = query.where(User.is_active == is_active)
            count_query = count_query.where(User.is_active == is_active)

        total = (await db.execute(count_query)).scalar() or 0
        query = query.order_by(User.created_at.desc()).offset(skip).limit(limit)
        result = await db.execute(query)
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, user: User) -> User:
        db.add(user)
        await db.flush()
        await db.refresh(user)
        return user

    async def update(self, db: AsyncSession, user: User, data: dict) -> User:
        for key, value in data.items():
            if value is not None and hasattr(user, key):
                setattr(user, key, value)
        await db.flush()
        await db.refresh(user)
        return user

    async def delete(self, db: AsyncSession, user: User) -> None:
        user.is_active = False
        await db.flush()

    async def count_by_org(self, db: AsyncSession, org_id: UUID) -> int:
        result = await db.execute(select(func.count()).select_from(User).where(User.organization_id == org_id))
        return result.scalar() or 0


user_repository = UserRepository()
