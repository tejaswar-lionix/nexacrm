"""AI Platform Endpoints."""
from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.dependencies import get_current_user
from app.users.models import User
from app.security.rbac import require_permission
from app.security.permissions import Permission
from app.ai.schemas import AIChatRequest, LeadScoreRequest, DealRiskRequest
from app.ai.agents.runtime import agent_runtime
from app.core.responses import success_response

router = APIRouter()


@router.post("/chat", summary="Conversational CRM AI Assistant")
async def chat(
    req: AIChatRequest,
    user: User = Depends(require_permission(Permission.AI_CHAT)),
    db: AsyncSession = Depends(get_db),
):
    resp = await agent_runtime.execute(db, user.organization_id, user.id, req)
    return success_response(resp.model_dump())


@router.post("/leads/{lead_id}/score", summary="AI Explainable Lead Scoring")
async def score_lead(
    lead_id: UUID,
    user: User = Depends(require_permission(Permission.AI_INSIGHTS)),
    db: AsyncSession = Depends(get_db),
):
    res = await agent_runtime.score_lead(db, user.organization_id, lead_id)
    return success_response(res.model_dump())


@router.post("/deals/{deal_id}/risk", summary="AI Deal Risk & Next-Best-Action Analysis")
async def deal_risk(
    deal_id: UUID,
    user: User = Depends(require_permission(Permission.AI_INSIGHTS)),
    db: AsyncSession = Depends(get_db),
):
    res = await agent_runtime.analyze_deal_risk(db, user.organization_id, deal_id)
    return success_response(res.model_dump())
