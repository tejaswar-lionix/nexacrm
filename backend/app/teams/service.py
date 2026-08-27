"""Team service layer."""
from typing import List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError
from app.core.logging import get_logger
from app.teams.models import Team, TeamMember, Territory
from app.teams.repository import team_repository
from app.teams.schemas import TeamCreate, TeamUpdate, TeamMemberCreate, TerritoryCreate

logger = get_logger("teams")


class TeamService:
    async def create_team(self, db: AsyncSession, org_id: UUID, data: TeamCreate, user_id: UUID) -> Team:
        team = Team(id=uuid4(), organization_id=org_id, name=data.name, description=data.description,
                    manager_id=data.manager_id, parent_team_id=data.parent_team_id, department=data.department, created_by=user_id)
        return await team_repository.create(db, team)

    async def get_team(self, db: AsyncSession, team_id: UUID, org_id: UUID) -> Team:
        team = await team_repository.get_by_id(db, team_id, org_id)
        if not team:
            raise NotFoundError("Team", team_id)
        return team

    async def list_teams(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20, search: Optional[str] = None) -> Tuple[List[Team], int]:
        return await team_repository.get_multi(db, org_id, skip=skip, limit=limit, search=search)

    async def update_team(self, db: AsyncSession, team_id: UUID, org_id: UUID, data: TeamUpdate) -> Team:
        team = await self.get_team(db, team_id, org_id)
        return await team_repository.update(db, team, data.model_dump(exclude_unset=True))

    async def add_member(self, db: AsyncSession, team_id: UUID, org_id: UUID, data: TeamMemberCreate, added_by: UUID) -> TeamMember:
        await self.get_team(db, team_id, org_id)
        member = TeamMember(id=uuid4(), organization_id=org_id, team_id=team_id, user_id=data.user_id, role=data.role, created_by=added_by)
        return await team_repository.add_member(db, member)

    async def get_members(self, db: AsyncSession, team_id: UUID, org_id: UUID) -> List[TeamMember]:
        return await team_repository.get_members(db, team_id, org_id)

    async def create_territory(self, db: AsyncSession, org_id: UUID, data: TerritoryCreate, user_id: UUID) -> Territory:
        territory = Territory(id=uuid4(), organization_id=org_id, name=data.name, description=data.description,
                              region=data.region, country=data.country, states=data.states, team_id=data.team_id,
                              assignment_rules=data.assignment_rules, created_by=user_id)
        return await team_repository.create_territory(db, territory)

    async def list_territories(self, db: AsyncSession, org_id: UUID) -> List[Territory]:
        return await team_repository.list_territories(db, org_id)


team_service = TeamService()
