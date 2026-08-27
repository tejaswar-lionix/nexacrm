"""Realistic Synthetic Seed Data Generator for ElevateIQ Softtech."""
import uuid
import asyncio
from datetime import datetime, timezone, timedelta
from app.database.session import async_session_factory
from app.auth.passwords import get_password_hash
from app.organizations.models import Organization, OrganizationMember
from app.users.models import User
from app.leads.models import Lead
from app.contacts.models import Contact
from app.accounts.models import Account
from app.deals.models import Deal
from app.pipelines.models import Pipeline, PipelineStage


async def seed():
    async with async_session_factory() as db:
        print("🌱 Seeding NexaCRM with realistic enterprise data...")
        org_id = uuid.UUID("11111111-1111-1111-1111-111111111111")
        
        # 1. Organization
        org = Organization(
            id=org_id, name="ElevateIQ Softtech", slug="elevateiq-softtech",
            industry="Software & AI Services", size="250-500", country="India", city="Hyderabad",
            plan="enterprise", is_active=True
        )
        db.add(org)

        # 2. Admin & Sales Users
        admin_id = uuid.UUID("22222222-2222-2222-2222-222222222222")
        admin = User(
            id=admin_id, organization_id=org_id, email="admin@elevateiq.io",
            password_hash=get_password_hash("Admin@123456"), full_name="Siddharth Rao",
            role="org_admin", title="Chief Technology Officer", department="Management", is_active=True
        )
        rep1_id = uuid.UUID("33333333-3333-3333-3333-333333333333")
        rep1 = User(
            id=rep1_id, organization_id=org_id, email="rahul.verma@elevateiq.io",
            password_hash=get_password_hash("Sales@123456"), full_name="Rahul Verma",
            role="sales_rep", title="Senior Account Executive", department="Sales", is_active=True
        )
        db.add_all([admin, rep1])

        # 3. Pipeline & Stages
        pipe_id = uuid.UUID("44444444-4444-4444-4444-444444444444")
        pipe = Pipeline(id=pipe_id, organization_id=org_id, name="Enterprise Direct Sales", is_default=True)
        db.add(pipe)

        # 4. Realistic Accounts
        acc1_id = uuid.UUID("55555555-5555-5555-5555-555555555555")
        acc1 = Account(
            id=acc1_id, organization_id=org_id, name="Bharat FinTech Solutions",
            industry="Financial Services", city="Mumbai", annual_revenue=150000000.0, health_score=92, owner_id=rep1_id
        )
        acc2_id = uuid.UUID("66666666-6666-6666-6666-666666666666")
        acc2 = Account(
            id=acc2_id, organization_id=org_id, name="Apex Cloud Healthcare",
            industry="Healthcare IT", city="Bengaluru", annual_revenue=85000000.0, health_score=78, owner_id=rep1_id
        )
        db.add_all([acc1, acc2])

        # 5. Contacts
        c1 = Contact(
            id=uuid.uuid4(), organization_id=org_id, first_name="Ananya", last_name="Sharma",
            email="ananya.sharma@bharatfintech.in", phone="+91 9876543210", job_title="VP of Engineering",
            account_id=acc1_id, owner_id=rep1_id
        )
        c2 = Contact(
            id=uuid.uuid4(), organization_id=org_id, first_name="Karthik", last_name="Nair",
            email="karthik.nair@apexhealth.io", phone="+91 9845123456", job_title="Director of Operations",
            account_id=acc2_id, owner_id=rep1_id
        )
        db.add_all([c1, c2])

        # 6. Deals
        d1 = Deal(
            id=uuid.uuid4(), organization_id=org_id, name="Bharat FinTech AI Platform License",
            amount=4500000.0, currency="INR", probability=80, stage="negotiation",
            pipeline_id=pipe_id, account_id=acc1_id, owner_id=rep1_id
        )
        d2 = Deal(
            id=uuid.uuid4(), organization_id=org_id, name="Apex Cloud CRM Migration",
            amount=1800000.0, currency="INR", probability=100, stage="closed_won",
            is_won=True, is_closed=True, pipeline_id=pipe_id, account_id=acc2_id, owner_id=rep1_id
        )
        db.add_all([d1, d2])

        # 7. Leads
        l1 = Lead(
            id=uuid.uuid4(), organization_id=org_id, first_name="Vikram", last_name="Mehta",
            email="vikram@indusretail.com", company_name="Indus Omnichannel Retail",
            status="qualified", source="linkedin", score=88, priority="high", owner_id=rep1_id
        )
        l2 = Lead(
            id=uuid.uuid4(), organization_id=org_id, first_name="Pooja", last_name="Hegde",
            email="pooja@zenithlogistics.in", company_name="Zenith Freight & Logistics",
            status="new", source="website", score=65, priority="medium", owner_id=rep1_id
        )
        db.add_all([l1, l2])

        await db.commit()
        print("✅ Seed data populated successfully!")

if __name__ == "__main__":
    asyncio.run(seed())
