"""Automated Lead Assignment Engine (Round-Robin & Territory)."""
from typing import List, Optional, Dict
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from app.users.models import User
from app.teams.models import Team, TeamMember, Territory
from app.leads.models import Lead
from app.core.logging import get_logger

logger = get_logger("lead_assignment")


class LeadAssignmentEngine:
    """Assigns incoming leads based on territory rules or team round-robin."""

    def __init__(self):
        self._round_robin_pointers: Dict[UUID, int] = {}

    async def auto_assign_lead(self, db: AsyncSession, org_id: UUID, lead: Lead) -> Optional[UUID]:
        """Find the best owner for a lead according to state/region or sales team."""
        # 1. Match Territory
        if lead.state or lead.country or lead.city:
            territories = (await db.execute(
                select(Territory).where(and_(Territory.organization_id == org_id, Territory.is_active == True))
            )).scalars().all()

            for terr in territories:
                rules = terr.assignment_rules or {}
                matched = False
                if lead.country and lead.country.lower() == (terr.country or "").lower():
                    matched = True
                if terr.states and lead.state:
                    state_list = terr.states.get("states", [])
                    if any(lead.state.lower() == s.lower() for s in state_list):
                        matched = True

                if matched and terr.team_id:
                    owner_id = await self._get_next_team_member(db, org_id, terr.team_id)
                    if owner_id:
                        lead.owner_id = owner_id
                        lead.team_id = terr.team_id
                        logger.info("Lead %s assigned via territory %s to user %s", lead.id, terr.name, owner_id)
                        return owner_id

        # 2. Fallback to General Sales Team Round Robin
        sales_team = (await db.execute(
            select(Team).where(and_(Team.organization_id == org_id, Team.is_active == True, Team.department == "Sales"))
        )).scalars().first()

        if sales_team:
            owner_id = await self._get_next_team_member(db, org_id, sales_team.id)
            if owner_id:
                lead.owner_id = owner_id
                lead.team_id = sales_team.id
                return owner_id

        return None

    async def _get_next_team_member(self, db: AsyncSession, org_id: UUID, team_id: UUID) -> Optional[UUID]:
        """Round-robin selector among active members of a team."""
        members = (await db.execute(
            select(TeamMember).where(and_(TeamMember.team_id == team_id, TeamMember.organization_id == org_id, TeamMember.is_active == True))
        )).scalars().all()

        if not members:
            return None

        current_idx = self._round_robin_pointers.get(team_id, 0)
        next_member = members[current_idx % len(members)]
        self._round_robin_pointers[team_id] = (current_idx + 1) % len(members)
        return next_member.user_id


lead_assignment_engine = LeadAssignmentEngine()
