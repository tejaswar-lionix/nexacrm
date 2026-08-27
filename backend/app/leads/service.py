"""Lead service layer with full business logic."""
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError, ConflictError, ValidationError
from app.core.events import event_bus, LeadCreated, LeadUpdated, LeadQualified, LeadConverted
from app.core.logging import get_logger
from app.leads.models import Lead
from app.leads.repository import lead_repository
from app.leads.schemas import LeadCreate, LeadUpdate, LeadBulkAssign, LeadBulkUpdate, LeadConvert, LeadImportResult

logger = get_logger("leads")


class LeadService:
    async def create_lead(self, db: AsyncSession, org_id: UUID, data: LeadCreate, user_id: UUID) -> Lead:
        # Check for duplicates
        duplicates = await lead_repository.find_duplicates(db, org_id, email=data.email, phone=data.phone, company=data.company_name)
        if duplicates and data.email:
            for dup in duplicates:
                if dup.email and dup.email.lower() == data.email.lower():
                    raise ConflictError(f"Lead with email '{data.email}' already exists", details={"duplicate_id": str(dup.id)})

        lead = Lead(
            id=uuid4(), organization_id=org_id, first_name=data.first_name, last_name=data.last_name,
            email=data.email, phone=data.phone, mobile=data.mobile, company_name=data.company_name,
            job_title=data.job_title, department=data.department, industry=data.industry, website=data.website,
            linkedin_url=data.linkedin_url, city=data.city, state=data.state, country=data.country,
            address=data.address, status="new", source=data.source, priority=data.priority,
            owner_id=data.owner_id or user_id, team_id=data.team_id,
            annual_revenue=data.annual_revenue, employee_count=data.employee_count,
            budget=data.budget, currency=data.currency, description=data.description, notes=data.notes,
            tags=data.tags or [], custom_fields=data.custom_fields or {}, created_by=user_id,
        )
        lead = await lead_repository.create(db, lead)
        logger.info("Lead created: %s %s (org=%s)", data.first_name, data.last_name, org_id)

        await event_bus.publish(LeadCreated(organization_id=org_id, user_id=user_id, entity_id=lead.id, data={"name": lead.full_name, "source": lead.source}))
        return lead

    async def get_lead(self, db: AsyncSession, lead_id: UUID, org_id: UUID) -> Lead:
        lead = await lead_repository.get_by_id(db, lead_id, org_id)
        if not lead:
            raise NotFoundError("Lead", lead_id)
        return lead

    async def list_leads(
        self, db: AsyncSession, org_id: UUID, *, skip: int = 0, limit: int = 20,
        search: Optional[str] = None, status: Optional[str] = None, source: Optional[str] = None,
        priority: Optional[str] = None, owner_id: Optional[UUID] = None,
        is_converted: Optional[bool] = None, sort_by: str = "created_at", sort_order: str = "desc"
    ) -> Tuple[List[Lead], int]:
        return await lead_repository.get_multi(
            db, org_id, skip=skip, limit=limit, search=search, status=status,
            source=source, priority=priority, owner_id=owner_id,
            is_converted=is_converted, sort_by=sort_by, sort_order=sort_order
        )

    async def update_lead(self, db: AsyncSession, lead_id: UUID, org_id: UUID, data: LeadUpdate, user_id: UUID) -> Lead:
        lead = await self.get_lead(db, lead_id, org_id)
        old_status = lead.status
        update_data = data.model_dump(exclude_unset=True)
        update_data["updated_by"] = user_id
        lead = await lead_repository.update(db, lead, update_data)

        if data.status and data.status != old_status:
            if data.status == "qualified":
                await event_bus.publish(LeadQualified(organization_id=org_id, user_id=user_id, entity_id=lead_id))

        await event_bus.publish(LeadUpdated(organization_id=org_id, user_id=user_id, entity_id=lead_id))
        return lead

    async def delete_lead(self, db: AsyncSession, lead_id: UUID, org_id: UUID, user_id: UUID) -> None:
        lead = await self.get_lead(db, lead_id, org_id)
        await lead_repository.soft_delete(db, lead, user_id)
        logger.info("Lead deleted: %s (org=%s)", lead_id, org_id)

    async def assign_lead(self, db: AsyncSession, lead_id: UUID, org_id: UUID, owner_id: UUID, user_id: UUID) -> Lead:
        lead = await self.get_lead(db, lead_id, org_id)
        return await lead_repository.update(db, lead, {"owner_id": owner_id, "updated_by": user_id})

    async def bulk_assign(self, db: AsyncSession, org_id: UUID, data: LeadBulkAssign, user_id: UUID) -> int:
        return await lead_repository.bulk_update(db, org_id, data.lead_ids, {"owner_id": data.owner_id, "updated_by": user_id})

    async def bulk_update(self, db: AsyncSession, org_id: UUID, data: LeadBulkUpdate, user_id: UUID) -> int:
        update_data = {}
        if data.status:
            update_data["status"] = data.status
        if data.priority:
            update_data["priority"] = data.priority
        if data.owner_id:
            update_data["owner_id"] = data.owner_id
        update_data["updated_by"] = user_id
        return await lead_repository.bulk_update(db, org_id, data.lead_ids, update_data)

    async def convert_lead(self, db: AsyncSession, lead_id: UUID, org_id: UUID, data: LeadConvert, user_id: UUID) -> Dict[str, Any]:
        lead = await self.get_lead(db, lead_id, org_id)
        if lead.is_converted:
            raise ValidationError("Lead is already converted")

        result: Dict[str, Any] = {"lead_id": str(lead_id)}

        if data.create_contact:
            from app.contacts.service import contact_service
            from app.contacts.schemas import ContactCreate
            contact_data = ContactCreate(
                first_name=lead.first_name, last_name=lead.last_name, email=lead.email,
                phone=lead.phone, mobile=lead.mobile, job_title=lead.job_title,
                department=lead.department, linkedin_url=lead.linkedin_url,
            )
            contact = await contact_service.create_contact(db, org_id, contact_data, user_id)
            lead.converted_contact_id = contact.id
            result["contact_id"] = str(contact.id)

        if data.create_account and lead.company_name:
            from app.accounts.service import account_service
            from app.accounts.schemas import AccountCreate
            account_data = AccountCreate(
                name=lead.company_name, industry=lead.industry, website=lead.website,
                city=lead.city, state=lead.state, country=lead.country,
                annual_revenue=lead.annual_revenue, employee_count=lead.employee_count,
            )
            account = await account_service.create_account(db, org_id, account_data, user_id)
            lead.converted_account_id = account.id
            result["account_id"] = str(account.id)

        lead.is_converted = True
        lead.converted_at = datetime.now(timezone.utc)
        lead.status = "converted"
        await db.flush()

        await event_bus.publish(LeadConverted(organization_id=org_id, user_id=user_id, entity_id=lead_id, data=result))
        logger.info("Lead converted: %s -> %s", lead_id, result)
        return result

    async def get_status_counts(self, db: AsyncSession, org_id: UUID) -> Dict[str, int]:
        return await lead_repository.count_by_status(db, org_id)

    async def find_duplicates(self, db: AsyncSession, org_id: UUID, email: Optional[str] = None,
                              phone: Optional[str] = None, company: Optional[str] = None) -> List[Lead]:
        return await lead_repository.find_duplicates(db, org_id, email=email, phone=phone, company=company)


lead_service = LeadService()
