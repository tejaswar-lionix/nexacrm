"""CSV & Excel Lead Importer with Schema Mapping and Validation."""
import io
import csv
from typing import Any, Dict, List, Optional
from uuid import UUID, uuid4
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from app.leads.models import Lead
from app.leads.repository import lead_repository
from app.leads.scoring import lead_scoring_engine
from app.core.logging import get_logger

logger = get_logger("lead_importer")


class LeadImportEngine:
    """Parses, validates, dedupes, and ingests batch lead data."""

    STANDARD_FIELD_MAP = {
        "first_name": ["first_name", "firstname", "first name", "fname", "given name"],
        "last_name": ["last_name", "lastname", "last name", "lname", "surname"],
        "email": ["email", "email_address", "work_email", "contact_email"],
        "phone": ["phone", "phone_number", "mobile", "contact_number", "tel"],
        "company_name": ["company", "company_name", "organization", "account_name", "business"],
        "job_title": ["title", "job_title", "designation", "role", "position"],
        "industry": ["industry", "vertical", "sector"],
        "city": ["city", "town", "location"],
        "state": ["state", "province", "region"],
        "country": ["country", "nation"],
        "annual_revenue": ["revenue", "annual_revenue", "turnover"],
    }

    def auto_map_headers(self, headers: List[str]) -> Dict[str, str]:
        """Automatically match CSV headers to standard CRM Lead fields."""
        mapping = {}
        for h in headers:
            clean_h = h.strip().lower()
            for field, aliases in self.STANDARD_FIELD_MAP.items():
                if clean_h in aliases:
                    mapping[h] = field
                    break
        return mapping

    async def process_csv_stream(
        self,
        db: AsyncSession,
        org_id: UUID,
        user_id: UUID,
        file_content: str,
        column_mapping: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        reader = csv.DictReader(io.StringIO(file_content))
        headers = reader.fieldnames or []
        mapping = column_mapping or self.auto_map_headers(headers)

        imported = 0
        skipped = 0
        duplicates = 0
        errors = 0
        error_details = []

        for row_idx, row in enumerate(reader, start=1):
            try:
                lead_data: Dict[str, Any] = {}
                for csv_col, val in row.items():
                    crm_field = mapping.get(csv_col)
                    if crm_field and val:
                        lead_data[crm_field] = val.strip()

                first_name = lead_data.get("first_name", "Unknown")
                last_name = lead_data.get("last_name", "")
                email = lead_data.get("email")

                if not first_name or (not email and not lead_data.get("phone")):
                    skipped += 1
                    continue

                # Duplicate Check
                if email:
                    dups = await lead_repository.find_duplicates(db, org_id, email=email)
                    if dups:
                        duplicates += 1
                        continue

                lead = Lead(
                    id=uuid4(),
                    organization_id=org_id,
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    phone=lead_data.get("phone"),
                    company_name=lead_data.get("company_name"),
                    job_title=lead_data.get("job_title"),
                    industry=lead_data.get("industry"),
                    city=lead_data.get("city"),
                    state=lead_data.get("state"),
                    country=lead_data.get("country", "India"),
                    status="new",
                    source="import",
                    priority="medium",
                    owner_id=user_id,
                    created_by=user_id,
                )
                
                # Auto-score
                score_info = lead_scoring_engine.evaluate_lead(lead)
                lead.score = score_info["score"]
                lead.score_factors = score_info["factors"]

                db.add(lead)
                imported += 1

            except Exception as e:
                errors += 1
                error_details.append({"row": row_idx, "error": str(e)})

        await db.commit()
        return {
            "imported": imported,
            "skipped": skipped,
            "duplicates": duplicates,
            "errors": errors,
            "error_details": error_details[:10],
        }


lead_import_engine = LeadImportEngine()
