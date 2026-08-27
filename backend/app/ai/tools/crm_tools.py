"""CRM Tools available to AI Agents with tenant validation."""
from typing import Any, Dict, List, Optional
from uuid import UUID
from sqlalchemy import select, and_, or_, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.leads.models import Lead
from app.contacts.models import Contact
from app.accounts.models import Account
from app.deals.models import Deal
from app.tasks.models import Task
from app.activities.models import Activity


class CRMTools:
    """Tool execution registry for LLM agent function calling."""

    @staticmethod
    async def search_leads(db: AsyncSession, org_id: UUID, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        s = f"%{query}%"
        q = select(Lead).where(and_(
            Lead.organization_id == org_id, Lead.is_deleted == False,
            or_(Lead.first_name.ilike(s), Lead.last_name.ilike(s), Lead.company_name.ilike(s))
        )).limit(limit)
        res = await db.execute(q)
        return [{"id": str(r.id), "name": f"{r.first_name} {r.last_name}", "company": r.company_name, "status": r.status, "score": r.score} for r in res.scalars().all()]

    @staticmethod
    async def get_lead(db: AsyncSession, org_id: UUID, lead_id: UUID) -> Optional[Dict[str, Any]]:
        q = select(Lead).where(and_(Lead.id == lead_id, Lead.organization_id == org_id, Lead.is_deleted == False))
        res = await db.execute(q)
        lead = res.scalar_one_or_none()
        if not lead: return None
        return {"id": str(lead.id), "name": lead.full_name, "email": lead.email, "company": lead.company_name, "status": lead.status, "score": lead.score, "priority": lead.priority}

    @staticmethod
    async def search_deals(db: AsyncSession, org_id: UUID, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        s = f"%{query}%"
        q = select(Deal).where(and_(Deal.organization_id == org_id, Deal.is_deleted == False, Deal.name.ilike(s))).limit(limit)
        res = await db.execute(q)
        return [{"id": str(r.id), "name": r.name, "amount": r.amount, "currency": r.currency, "stage": r.stage, "probability": r.probability} for r in res.scalars().all()]

    @staticmethod
    async def get_deal(db: AsyncSession, org_id: UUID, deal_id: UUID) -> Optional[Dict[str, Any]]:
        q = select(Deal).where(and_(Deal.id == deal_id, Deal.organization_id == org_id, Deal.is_deleted == False))
        res = await db.execute(q)
        d = res.scalar_one_or_none()
        if not d: return None
        return {"id": str(d.id), "name": d.name, "amount": d.amount, "stage": d.stage, "risk_level": d.risk_level, "probability": d.probability}

    @staticmethod
    async def get_sales_metrics(db: AsyncSession, org_id: UUID) -> Dict[str, Any]:
        total_leads = (await db.execute(select(func.count()).select_from(Lead).where(and_(Lead.organization_id == org_id, Lead.is_deleted == False)))).scalar() or 0
        total_deals = (await db.execute(select(func.count()).select_from(Deal).where(and_(Deal.organization_id == org_id, Deal.is_deleted == False)))).scalar() or 0
        won_revenue = (await db.execute(select(func.sum(Deal.amount)).where(and_(Deal.organization_id == org_id, Deal.is_won == True, Deal.is_deleted == False)))).scalar() or 0.0
        return {"total_leads": total_leads, "total_deals": total_deals, "won_revenue": float(won_revenue)}
