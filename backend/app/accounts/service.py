"""Account service layer."""
from typing import List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError
from app.core.events import event_bus, AccountCreated
from app.core.logging import get_logger
from app.accounts.models import Account
from app.accounts.repository import account_repository
from app.accounts.schemas import AccountCreate, AccountUpdate

logger = get_logger("accounts")


class AccountService:
    async def create_account(self, db: AsyncSession, org_id: UUID, data: AccountCreate, user_id: UUID) -> Account:
        account = Account(
            id=uuid4(), organization_id=org_id, name=data.name, domain=data.domain, website=data.website,
            industry=data.industry, size=data.size, type=data.type, description=data.description,
            city=data.city, state=data.state, country=data.country, address=data.address, phone=data.phone,
            annual_revenue=data.annual_revenue, employee_count=data.employee_count, currency=data.currency,
            owner_id=data.owner_id or user_id, team_id=data.team_id, parent_account_id=data.parent_account_id,
            tags=data.tags or [], custom_fields=data.custom_fields or {}, created_by=user_id,
        )
        account = await account_repository.create(db, account)
        await event_bus.publish(AccountCreated(organization_id=org_id, user_id=user_id, entity_id=account.id))
        return account

    async def get_account(self, db: AsyncSession, account_id: UUID, org_id: UUID) -> Account:
        account = await account_repository.get_by_id(db, account_id, org_id)
        if not account: raise NotFoundError("Account", account_id)
        return account

    async def list_accounts(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20,
                            search: Optional[str] = None, industry: Optional[str] = None, type: Optional[str] = None,
                            owner_id: Optional[UUID] = None) -> Tuple[List[Account], int]:
        return await account_repository.get_multi(db, org_id, skip=skip, limit=limit, search=search, industry=industry, type=type, owner_id=owner_id)

    async def update_account(self, db: AsyncSession, account_id: UUID, org_id: UUID, data: AccountUpdate, user_id: UUID) -> Account:
        account = await self.get_account(db, account_id, org_id)
        update_data = data.model_dump(exclude_unset=True); update_data["updated_by"] = user_id
        return await account_repository.update(db, account, update_data)

    async def delete_account(self, db: AsyncSession, account_id: UUID, org_id: UUID, user_id: UUID) -> None:
        account = await self.get_account(db, account_id, org_id)
        await account_repository.soft_delete(db, account, user_id)

    async def calculate_health_score(self, db: AsyncSession, account_id: UUID, org_id: UUID) -> dict:
        account = await self.get_account(db, account_id, org_id)
        factors = {}
        score = 50
        # Engagement factor
        if account.open_deal_count > 0:
            factors["active_deals"] = min(20, account.open_deal_count * 5)
            score += factors["active_deals"]
        # Revenue factor
        if account.won_deal_value > 0:
            factors["revenue_history"] = 15
            score += 15
        # Support factor
        if account.open_ticket_count == 0:
            factors["no_open_tickets"] = 10
            score += 10
        elif account.open_ticket_count > 3:
            factors["high_ticket_volume"] = -15
            score -= 15
        # Cap score
        score = max(0, min(100, score))
        level = "excellent" if score >= 80 else "good" if score >= 60 else "at_risk" if score >= 40 else "critical"
        account.health_score = score
        account.health_level = level
        account.health_factors = factors
        await db.flush()
        return {"score": score, "level": level, "factors": factors}


account_service = AccountService()
