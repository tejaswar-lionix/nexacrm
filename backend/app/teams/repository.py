"""Team repository."""
from typing import List, Optional, Tuple
from uuid import UUID
from sqlalchemy import func, select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.teams.models import Team, TeamMember, Territory


class TeamRepository:
    async def get_by_id(self, db: AsyncSession, team_id: UUID, org_id: UUID) -> Optional[Team]:
        result = await db.execute(select(Team).where(and_(Team.id == team_id, Team.organization_id == org_id, Team.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20, search: Optional[str] = None) -> Tuple[List[Team], int]:
        query = select(Team).where(and_(Team.organization_id == org_id, Team.is_deleted == False))
        count_q = select(func.count()).select_from(Team).where(and_(Team.organization_id == org_id, Team.is_deleted == False))
        if search:
            query = query.where(Team.name.ilike(f"%{search}%"))
            count_q = count_q.where(Team.name.ilike(f"%{search}%"))
        total = (await db.execute(count_q)).scalar() or 0
        result = await db.execute(query.order_by(Team.name).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, team: Team) -> Team:
        db.add(team)
        await db.flush()
        await db.refresh(team)
        return team

    async def update(self, db: AsyncSession, team: Team, data: dict) -> Team:
        for k, v in data.items():
            if v is not None and hasattr(team, k):
                setattr(team, k, v)
        await db.flush()
        await db.refresh(team)
        return team

    async def add_member(self, db: AsyncSession, member: TeamMember) -> TeamMember:
        db.add(member)
        await db.flush()
        return member

    async def get_members(self, db: AsyncSession, team_id: UUID, org_id: UUID) -> List[TeamMember]:
        result = await db.execute(select(TeamMember).where(and_(TeamMember.team_id == team_id, TeamMember.organization_id == org_id)))
        return list(result.scalars().all())

    async def get_territory(self, db: AsyncSession, territory_id: UUID, org_id: UUID) -> Optional[Territory]:
        result = await db.execute(select(Territory).where(and_(Territory.id == territory_id, Territory.organization_id == org_id)))
        return result.scalar_one_or_none()

    async def list_territories(self, db: AsyncSession, org_id: UUID) -> List[Territory]:
        result = await db.execute(select(Territory).where(and_(Territory.organization_id == org_id, Territory.is_active == True)))
        return list(result.scalars().all())

    async def create_territory(self, db: AsyncSession, territory: Territory) -> Territory:
        db.add(territory)
        await db.flush()
        await db.refresh(territory)
        return territory


team_repository = TeamRepository()
