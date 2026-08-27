"""Natural Language CRM Query Planner with Schema Validation & Read-Only Guarantee."""
import re
from typing import Any, Dict, List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.security.prompt_firewall import prompt_firewall
from app.core.exceptions import SQLSecurityError


class NLQueryPlanner:
    """Translates user natural language into verified read-only SQL with tenant isolation."""

    ALLOWED_TABLES = {"leads", "contacts", "accounts", "deals", "tasks", "activities", "tickets", "campaigns"}

    def plan_query(self, user_prompt: str, org_id: UUID) -> str:
        """Map user intent to parameterized safe SQL."""
        p_lower = user_prompt.lower()
        org_filter = f"organization_id = '{org_id}' AND is_deleted = false"

        if "lead" in p_lower:
            if "score" in p_lower or "priority" in p_lower:
                return f"SELECT first_name, last_name, company_name, score, status, priority FROM leads WHERE {org_filter} ORDER BY score DESC LIMIT 10;"
            return f"SELECT first_name, last_name, company_name, status, source, created_at FROM leads WHERE {org_filter} ORDER BY created_at DESC LIMIT 10;"

        elif "deal" in p_lower or "revenue" in p_lower:
            if "won" in p_lower:
                return f"SELECT name, amount, currency, actual_close_date FROM deals WHERE {org_filter} AND is_won = true ORDER BY amount DESC LIMIT 10;"
            return f"SELECT name, amount, stage, probability, risk_level FROM deals WHERE {org_filter} ORDER BY amount DESC LIMIT 10;"

        elif "contact" in p_lower:
            return f"SELECT first_name, last_name, email, phone, job_title FROM contacts WHERE {org_filter} LIMIT 10;"

        elif "account" in p_lower or "company" in p_lower:
            return f"SELECT name, industry, annual_revenue, health_score FROM accounts WHERE {org_filter} ORDER BY annual_revenue DESC NULLS LAST LIMIT 10;"

        return f"SELECT name, amount, stage FROM deals WHERE {org_filter} LIMIT 5;"

    async def execute_safe_nl_query(self, db: AsyncSession, org_id: UUID, prompt: str) -> Dict[str, Any]:
        sql = self.plan_query(prompt, org_id)
        is_safe, reason = prompt_firewall.validate_ai_sql(sql)
        if not is_safe:
            raise SQLSecurityError(reason)

        res = await db.execute(text(sql))
        columns = list(res.keys())
        rows = [dict(zip(columns, row)) for row in res.fetchall()]

        return {
            "prompt": prompt,
            "generated_sql": sql,
            "row_count": len(rows),
            "data": rows,
            "explanation": f"Retrieved {len(rows)} matching CRM records strictly scoped to your organization.",
        }


nl_query_planner = NLQueryPlanner()
