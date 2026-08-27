"""Deal service layer."""
from datetime import datetime, timezone, date
from typing import Any, Dict, List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError, ValidationError
from app.core.events import event_bus, DealCreated, DealStageChanged, DealWon, DealLost
from app.core.logging import get_logger
from app.deals.models import Deal
from app.deals.repository import deal_repository
from app.deals.schemas import DealCreate, DealUpdate, DealStageChange

logger = get_logger("deals")

STAGE_PROBABILITIES = {"new_lead": 10, "qualified": 25, "discovery": 40, "proposal": 60, "negotiation": 80, "closed_won": 100, "closed_lost": 0}


class DealService:
    async def create_deal(self, db: AsyncSession, org_id: UUID, data: DealCreate, user_id: UUID) -> Deal:
        probability = data.probability or STAGE_PROBABILITIES.get(data.stage, 0)
        weighted = data.amount * (probability / 100)
        deal = Deal(
            id=uuid4(), organization_id=org_id, name=data.name, description=data.description,
            amount=data.amount, currency=data.currency, probability=probability, weighted_amount=weighted,
            pipeline_id=data.pipeline_id, stage=data.stage, stage_entered_at=datetime.now(timezone.utc),
            expected_close_date=data.expected_close_date, account_id=data.account_id,
            primary_contact_id=data.primary_contact_id, owner_id=data.owner_id or user_id,
            team_id=data.team_id, source_lead_id=data.source_lead_id,
            products=data.products or [], tags=data.tags or [], custom_fields=data.custom_fields or {},
            notes=data.notes, created_by=user_id,
        )
        deal = await deal_repository.create(db, deal)
        await event_bus.publish(DealCreated(organization_id=org_id, user_id=user_id, entity_id=deal.id, data={"name": deal.name, "amount": deal.amount}))
        return deal

    async def get_deal(self, db: AsyncSession, deal_id: UUID, org_id: UUID) -> Deal:
        deal = await deal_repository.get_by_id(db, deal_id, org_id)
        if not deal: raise NotFoundError("Deal", deal_id)
        return deal

    async def list_deals(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20,
                         search: Optional[str] = None, stage: Optional[str] = None, pipeline_id: Optional[UUID] = None,
                         owner_id: Optional[UUID] = None, account_id: Optional[UUID] = None,
                         is_closed: Optional[bool] = None) -> Tuple[List[Deal], int]:
        return await deal_repository.get_multi(db, org_id, skip=skip, limit=limit, search=search, stage=stage,
                                                pipeline_id=pipeline_id, owner_id=owner_id, account_id=account_id, is_closed=is_closed)

    async def update_deal(self, db: AsyncSession, deal_id: UUID, org_id: UUID, data: DealUpdate, user_id: UUID) -> Deal:
        deal = await self.get_deal(db, deal_id, org_id)
        update_data = data.model_dump(exclude_unset=True)
        update_data["updated_by"] = user_id
        if "amount" in update_data or "probability" in update_data:
            amount = update_data.get("amount", deal.amount)
            prob = update_data.get("probability", deal.probability)
            update_data["weighted_amount"] = amount * (prob / 100)
        return await deal_repository.update(db, deal, update_data)

    async def change_stage(self, db: AsyncSession, deal_id: UUID, org_id: UUID, data: DealStageChange, user_id: UUID) -> Deal:
        deal = await self.get_deal(db, deal_id, org_id)
        old_stage = deal.stage
        new_stage = data.stage
        probability = data.probability or STAGE_PROBABILITIES.get(new_stage, deal.probability)
        update_data = {
            "stage": new_stage, "probability": probability, "weighted_amount": deal.amount * (probability / 100),
            "stage_entered_at": datetime.now(timezone.utc), "updated_by": user_id,
        }
        if new_stage == "closed_won":
            update_data.update({"is_won": True, "is_closed": True, "actual_close_date": date.today()})
        elif new_stage == "closed_lost":
            update_data.update({"is_lost": True, "is_closed": True, "actual_close_date": date.today()})
        deal = await deal_repository.update(db, deal, update_data)

        await event_bus.publish(DealStageChanged(organization_id=org_id, user_id=user_id, entity_id=deal_id,
                                                  data={"old_stage": old_stage, "new_stage": new_stage}))
        if new_stage == "closed_won":
            await event_bus.publish(DealWon(organization_id=org_id, user_id=user_id, entity_id=deal_id, data={"amount": deal.amount}))
        elif new_stage == "closed_lost":
            await event_bus.publish(DealLost(organization_id=org_id, user_id=user_id, entity_id=deal_id))
        return deal

    async def delete_deal(self, db: AsyncSession, deal_id: UUID, org_id: UUID, user_id: UUID) -> None:
        deal = await self.get_deal(db, deal_id, org_id)
        await deal_repository.soft_delete(db, deal, user_id)

    async def get_pipeline_summary(self, db: AsyncSession, org_id: UUID, pipeline_id: Optional[UUID] = None) -> List[dict]:
        return await deal_repository.get_pipeline_summary(db, org_id, pipeline_id)

    async def get_won_revenue(self, db: AsyncSession, org_id: UUID) -> float:
        return await deal_repository.get_won_revenue(db, org_id)


deal_service = DealService()
