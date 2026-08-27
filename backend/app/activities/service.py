"""Activity service layer."""
from typing import List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError
from app.activities.models import Activity
from app.activities.repository import activity_repository
from app.activities.schemas import ActivityCreate, ActivityUpdate


class ActivityService:
    async def create_activity(self, db: AsyncSession, org_id: UUID, data: ActivityCreate, user_id: UUID) -> Activity:
        activity = Activity(
            id=uuid4(), organization_id=org_id, type=data.type, subject=data.subject,
            description=data.description, status=data.status, priority=data.priority,
            lead_id=data.lead_id, contact_id=data.contact_id, account_id=data.account_id,
            deal_id=data.deal_id, owner_id=data.owner_id or user_id,
            start_at=data.start_at, end_at=data.end_at, duration_minutes=data.duration_minutes,
            outcome=data.outcome, location=data.location, created_by=user_id,
        )
        return await activity_repository.create(db, activity)

    async def get_activity(self, db: AsyncSession, act_id: UUID, org_id: UUID) -> Activity:
        activity = await activity_repository.get_by_id(db, act_id, org_id)
        if not activity: raise NotFoundError("Activity", act_id)
        return activity

    async def list_activities(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20,
                              type: Optional[str] = None, lead_id: Optional[UUID] = None, contact_id: Optional[UUID] = None,
                              account_id: Optional[UUID] = None, deal_id: Optional[UUID] = None) -> Tuple[List[Activity], int]:
        return await activity_repository.get_multi(db, org_id, skip=skip, limit=limit, type=type,
                                                    lead_id=lead_id, contact_id=contact_id, account_id=account_id, deal_id=deal_id)

    async def update_activity(self, db: AsyncSession, act_id: UUID, org_id: UUID, data: ActivityUpdate, user_id: UUID) -> Activity:
        activity = await self.get_activity(db, act_id, org_id)
        return await activity_repository.update(db, activity, {**data.model_dump(exclude_unset=True), "updated_by": user_id})

    async def get_timeline(self, db: AsyncSession, org_id: UUID, lead_id: Optional[UUID] = None,
                           contact_id: Optional[UUID] = None, account_id: Optional[UUID] = None,
                           deal_id: Optional[UUID] = None) -> List[Activity]:
        return await activity_repository.get_timeline(db, org_id, lead_id=lead_id, contact_id=contact_id,
                                                       account_id=account_id, deal_id=deal_id)


activity_service = ActivityService()
