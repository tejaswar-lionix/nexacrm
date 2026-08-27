"""Account repository."""
from typing import List, Optional, Tuple
from uuid import UUID
from datetime import datetime, timezone
from sqlalchemy import func, select, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.accounts.models import Account


class AccountRepository:
    async def get_by_id(self, db: AsyncSession, account_id: UUID, org_id: UUID) -> Optional[Account]:
        result = await db.execute(select(Account).where(and_(Account.id == account_id, Account.organization_id == org_id, Account.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, *, skip: int = 0, limit: int = 20,
                        search: Optional[str] = None, industry: Optional[str] = None, type: Optional[str] = None,
                        owner_id: Optional[UUID] = None, sort_by: str = "created_at", sort_order: str = "desc") -> Tuple[List[Account], int]:
        base = and_(Account.organization_id == org_id, Account.is_deleted == False)
        query = select(Account).where(base)
        count_q = select(func.count()).select_from(Account).where(base)
        if search:
            s = f"%{search}%"
            sf = or_(Account.name.ilike(s), Account.domain.ilike(s), Account.industry.ilike(s))
            query = query.where(sf); count_q = count_q.where(sf)
        if industry:
            query = query.where(Account.industry == industry); count_q = count_q.where(Account.industry == industry)
        if type:
            query = query.where(Account.type == type); count_q = count_q.where(Account.type == type)
        if owner_id:
            query = query.where(Account.owner_id == owner_id); count_q = count_q.where(Account.owner_id == owner_id)
        total = (await db.execute(count_q)).scalar() or 0
        order_col = getattr(Account, sort_by, Account.created_at)
        order = order_col.desc() if sort_order == "desc" else order_col.asc()
        result = await db.execute(query.order_by(order).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, account: Account) -> Account:
        db.add(account); await db.flush(); await db.refresh(account); return account

    async def update(self, db: AsyncSession, account: Account, data: dict) -> Account:
        for k, v in data.items():
            if v is not None and hasattr(account, k): setattr(account, k, v)
        account.updated_at = datetime.now(timezone.utc)
        await db.flush(); await db.refresh(account); return account

    async def soft_delete(self, db: AsyncSession, account: Account, user_id: UUID) -> None:
        account.is_deleted = True; account.deleted_at = datetime.now(timezone.utc); account.deleted_by = user_id
        await db.flush()


account_repository = AccountRepository()
