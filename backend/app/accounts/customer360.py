"""Unified Customer 360 Aggregator."""
from typing import Any, Dict, List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, desc
from app.accounts.models import Account
from app.contacts.models import Contact
from app.deals.models import Deal
from app.activities.models import Activity
from app.tickets.models import Ticket
from app.documents.models import Document


class Customer360Service:
    """Assembles all related account data into a single unified 360 profile."""

    async def get_full_profile(self, db: AsyncSession, org_id: UUID, account_id: UUID) -> Dict[str, Any]:
        # Account
        account = (await db.execute(
            select(Account).where(and_(Account.id == account_id, Account.organization_id == org_id, Account.is_deleted == False))
        )).scalar_one_or_none()

        if not account:
            return {}

        # Contacts
        contacts = (await db.execute(
            select(Contact).where(and_(Contact.account_id == account_id, Contact.organization_id == org_id, Contact.is_deleted == False))
        )).scalars().all()

        # Deals
        deals = (await db.execute(
            select(Deal).where(and_(Deal.account_id == account_id, Deal.organization_id == org_id, Deal.is_deleted == False))
        )).scalars().all()

        # Recent Activities
        activities = (await db.execute(
            select(Activity).where(and_(Activity.account_id == account_id, Activity.organization_id == org_id, Activity.is_deleted == False))
            .order_by(desc(Activity.created_at)).limit(20)
        )).scalars().all()

        # Tickets
        tickets = (await db.execute(
            select(Ticket).where(and_(Ticket.account_id == account_id, Ticket.organization_id == org_id, Ticket.is_deleted == False))
        )).scalars().all()

        # Documents
        docs = (await db.execute(
            select(Document).where(and_(Document.account_id == account_id, Document.organization_id == org_id, Document.is_deleted == False))
        )).scalars().all()

        return {
            "account": {
                "id": str(account.id),
                "name": account.name,
                "domain": account.domain,
                "industry": account.industry,
                "size": account.size,
                "city": account.city,
                "country": account.country,
                "health_score": account.health_score,
                "health_level": account.health_level,
                "annual_revenue": account.annual_revenue,
            },
            "contacts": [{"id": str(c.id), "name": c.full_name, "email": c.email, "title": c.job_title, "phone": c.phone} for c in contacts],
            "deals": [{"id": str(d.id), "name": d.name, "amount": d.amount, "stage": d.stage, "probability": d.probability, "risk": d.risk_level} for d in deals],
            "timeline": [{"id": str(a.id), "type": a.type, "subject": a.subject, "created_at": a.created_at.isoformat()} for a in activities],
            "tickets": [{"id": str(t.id), "subject": t.subject, "status": t.status, "priority": t.priority} for t in tickets],
            "documents": [{"id": str(dc.id), "name": dc.name, "size": dc.file_size, "type": dc.file_type} for dc in docs],
            "ai_insights": {
                "relationship_strength": "High",
                "churn_risk": "Low",
                "expansion_potential": "Excellent (Add-on AI Modules)",
                "recommended_action": "Present annual renewal and multi-year commitment terms.",
            }
        }


customer_360_service = Customer360Service()
