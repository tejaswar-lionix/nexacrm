"""Global search service across all CRM entities."""
from typing import Any, Dict, List, Optional
from uuid import UUID
from sqlalchemy import or_, func, select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.leads.models import Lead
from app.contacts.models import Contact
from app.accounts.models import Account
from app.deals.models import Deal
from app.tasks.models import Task
from app.core.logging import get_logger

logger = get_logger("search")


class SearchService:
    async def global_search(self, db: AsyncSession, org_id: UUID, query: str, entity_types: Optional[List[str]] = None,
                            limit: int = 20) -> Dict[str, List[Dict[str, Any]]]:
        results: Dict[str, List[Dict[str, Any]]] = {}
        s = f"%{query}%"
        types = entity_types or ["leads", "contacts", "accounts", "deals", "tasks"]

        if "leads" in types:
            q = select(Lead).where(and_(
                Lead.organization_id == org_id, Lead.is_deleted == False,
                or_(Lead.first_name.ilike(s), Lead.last_name.ilike(s), Lead.email.ilike(s), Lead.company_name.ilike(s))
            )).limit(limit)
            res = await db.execute(q)
            results["leads"] = [{"id": str(r.id), "type": "lead", "title": f"{r.first_name} {r.last_name}",
                                  "subtitle": r.company_name, "status": r.status} for r in res.scalars().all()]

        if "contacts" in types:
            q = select(Contact).where(and_(
                Contact.organization_id == org_id, Contact.is_deleted == False,
                or_(Contact.first_name.ilike(s), Contact.last_name.ilike(s), Contact.email.ilike(s))
            )).limit(limit)
            res = await db.execute(q)
            results["contacts"] = [{"id": str(r.id), "type": "contact", "title": f"{r.first_name} {r.last_name}",
                                     "subtitle": r.job_title} for r in res.scalars().all()]

        if "accounts" in types:
            q = select(Account).where(and_(
                Account.organization_id == org_id, Account.is_deleted == False,
                or_(Account.name.ilike(s), Account.domain.ilike(s), Account.industry.ilike(s))
            )).limit(limit)
            res = await db.execute(q)
            results["accounts"] = [{"id": str(r.id), "type": "account", "title": r.name,
                                     "subtitle": r.industry} for r in res.scalars().all()]

        if "deals" in types:
            q = select(Deal).where(and_(
                Deal.organization_id == org_id, Deal.is_deleted == False,
                Deal.name.ilike(s)
            )).limit(limit)
            res = await db.execute(q)
            results["deals"] = [{"id": str(r.id), "type": "deal", "title": r.name,
                                  "subtitle": f"{r.currency} {r.amount:,.0f}", "status": r.stage} for r in res.scalars().all()]

        if "tasks" in types:
            q = select(Task).where(and_(
                Task.organization_id == org_id, Task.is_deleted == False,
                Task.title.ilike(s)
            )).limit(limit)
            res = await db.execute(q)
            results["tasks"] = [{"id": str(r.id), "type": "task", "title": r.title,
                                  "status": r.status} for r in res.scalars().all()]

        return results


search_service = SearchService()
