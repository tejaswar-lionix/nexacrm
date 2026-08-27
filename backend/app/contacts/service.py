"""Contact service layer."""
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError, ConflictError
from app.core.events import event_bus, ContactCreated
from app.core.logging import get_logger
from app.contacts.models import Contact
from app.contacts.repository import contact_repository
from app.contacts.schemas import ContactCreate, ContactUpdate

logger = get_logger("contacts")


class ContactService:
    async def create_contact(self, db: AsyncSession, org_id: UUID, data: ContactCreate, user_id: UUID) -> Contact:
        if data.email:
            duplicates = await contact_repository.find_duplicates(db, org_id, email=data.email)
            if duplicates:
                raise ConflictError(f"Contact with email '{data.email}' already exists", details={"duplicate_id": str(duplicates[0].id)})

        contact = Contact(
            id=uuid4(), organization_id=org_id, first_name=data.first_name, last_name=data.last_name,
            email=data.email, phone=data.phone, mobile=data.mobile, job_title=data.job_title,
            department=data.department, linkedin_url=data.linkedin_url, twitter_url=data.twitter_url,
            account_id=data.account_id, owner_id=data.owner_id or user_id,
            city=data.city, state=data.state, country=data.country, address=data.address,
            description=data.description, tags=data.tags or [], custom_fields=data.custom_fields or {},
            is_primary=data.is_primary, created_by=user_id,
        )
        contact = await contact_repository.create(db, contact)
        await event_bus.publish(ContactCreated(organization_id=org_id, user_id=user_id, entity_id=contact.id))
        return contact

    async def get_contact(self, db: AsyncSession, contact_id: UUID, org_id: UUID) -> Contact:
        contact = await contact_repository.get_by_id(db, contact_id, org_id)
        if not contact:
            raise NotFoundError("Contact", contact_id)
        return contact

    async def list_contacts(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20,
                            search: Optional[str] = None, account_id: Optional[UUID] = None,
                            owner_id: Optional[UUID] = None) -> Tuple[List[Contact], int]:
        return await contact_repository.get_multi(db, org_id, skip=skip, limit=limit, search=search, account_id=account_id, owner_id=owner_id)

    async def update_contact(self, db: AsyncSession, contact_id: UUID, org_id: UUID, data: ContactUpdate, user_id: UUID) -> Contact:
        contact = await self.get_contact(db, contact_id, org_id)
        update_data = data.model_dump(exclude_unset=True)
        update_data["updated_by"] = user_id
        return await contact_repository.update(db, contact, update_data)

    async def delete_contact(self, db: AsyncSession, contact_id: UUID, org_id: UUID, user_id: UUID) -> None:
        contact = await self.get_contact(db, contact_id, org_id)
        await contact_repository.soft_delete(db, contact, user_id)

    async def find_duplicates(self, db: AsyncSession, org_id: UUID, email: Optional[str] = None, phone: Optional[str] = None) -> List[Contact]:
        return await contact_repository.find_duplicates(db, org_id, email=email, phone=phone)

    async def get_by_account(self, db: AsyncSession, account_id: UUID, org_id: UUID) -> List[Contact]:
        return await contact_repository.get_by_account(db, account_id, org_id)

    async def merge_contacts(self, db: AsyncSession, org_id: UUID, primary_id: UUID, secondary_ids: List[UUID], user_id: UUID) -> Contact:
        primary = await self.get_contact(db, primary_id, org_id)
        for sec_id in secondary_ids:
            secondary = await self.get_contact(db, sec_id, org_id)
            # Merge data: fill empty fields from secondary into primary
            for field in ["phone", "mobile", "job_title", "department", "linkedin_url", "city", "state", "country"]:
                if not getattr(primary, field) and getattr(secondary, field):
                    setattr(primary, field, getattr(secondary, field))
            primary.email_count += secondary.email_count
            primary.call_count += secondary.call_count
            primary.meeting_count += secondary.meeting_count
            await contact_repository.soft_delete(db, secondary, user_id)
        await db.flush()
        await db.refresh(primary)
        logger.info("Contacts merged: primary=%s, secondary=%s", primary_id, secondary_ids)
        return primary


contact_service = ContactService()
