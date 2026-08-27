"""User service layer."""
from typing import Any, Dict, List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.auth.passwords import get_password_hash
from app.core.exceptions import ConflictError, NotFoundError
from app.core.logging import get_logger
from app.users.models import User
from app.users.repository import user_repository
from app.users.schemas import UserCreate, UserUpdate

logger = get_logger("users")


class UserService:
    async def create_user(self, db: AsyncSession, org_id: UUID, data: UserCreate, created_by: Optional[UUID] = None) -> User:
        existing = await user_repository.get_by_email(db, data.email)
        if existing:
            raise ConflictError(f"User with email '{data.email}' already exists")
        user = User(
            id=uuid4(), organization_id=org_id, email=data.email,
            password_hash=get_password_hash(data.password), full_name=data.full_name,
            phone=data.phone, role=data.role, title=data.title, department=data.department,
            timezone=data.timezone, locale=data.locale, is_active=True,
        )
        return await user_repository.create(db, user)

    async def get_user(self, db: AsyncSession, user_id: UUID, org_id: UUID) -> User:
        user = await user_repository.get_by_id(db, user_id, org_id)
        if not user:
            raise NotFoundError("User", user_id)
        return user

    async def list_users(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20,
                         search: Optional[str] = None, role: Optional[str] = None, is_active: Optional[bool] = None) -> Tuple[List[User], int]:
        return await user_repository.get_multi(db, org_id, skip=skip, limit=limit, search=search, role=role, is_active=is_active)

    async def update_user(self, db: AsyncSession, user_id: UUID, org_id: UUID, data: UserUpdate) -> User:
        user = await self.get_user(db, user_id, org_id)
        update_data = data.model_dump(exclude_unset=True)
        return await user_repository.update(db, user, update_data)

    async def delete_user(self, db: AsyncSession, user_id: UUID, org_id: UUID) -> None:
        user = await self.get_user(db, user_id, org_id)
        await user_repository.delete(db, user)
        logger.info("User deactivated: %s", user.email)

    async def count_users(self, db: AsyncSession, org_id: UUID) -> int:
        return await user_repository.count_by_org(db, org_id)


user_service = UserService()
