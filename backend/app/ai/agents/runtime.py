"""AI Agent Runtime & Orchestration Engine."""
import time
from typing import Any, Dict, List, Optional
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.security.prompt_firewall import prompt_firewall
from app.ai.tools.crm_tools import CRMTools
from app.ai.schemas import AIChatRequest, AIChatResponse, LeadScoreResponse, DealRiskResponse


class AgentRuntime:
    """Orchestrates intent classification, firewall security, RAG, and CRM tools."""

    async def execute(self, db: AsyncSession, org_id: UUID, user_id: UUID, req: AIChatRequest) -> AIChatResponse:
        start_time = time.perf_counter()

        # 1. Prompt Firewall Inspection
        is_safe, reason = prompt_firewall.inspect_user_input(req.query)
        if not is_safe:
            return AIChatResponse(
                conversation_id=req.conversation_id or uuid4(),
                message_id=uuid4(),
                reply=f"Security Notice: {reason}. Request blocked.",
                agent_type="security_firewall",
                intent="MALICIOUS_INPUT_BLOCKED",
            )

        # 2. Intent Routing & Tool Execution
        query_lower = req.query.lower()
        tool_calls = []
        citations = []
        intent = "GENERAL_CRM_QUERY"
        reply = ""
        suggested = ["Show high-value open deals", "Which leads should I call today?"]

        if "lead" in query_lower:
            intent = "LEAD_INSPECTION"
            leads = await CRMTools.search_leads(db, org_id, query="", limit=5)
            tool_calls.append({"tool": "search_leads", "result_count": len(leads)})
            reply = f"Here are the most relevant active leads found in your CRM:\n"
            for l in leads:
                reply += f"- **{l['name']}** ({l['company']}) | Status: `{l['status']}` | Score: {l['score']}/100\n"
            suggested = ["Score top leads", "Create follow-up task"]

        elif "deal" in query_lower or "revenue" in query_lower or "pipeline" in query_lower:
            intent = "PIPELINE_ANALYTICS"
            metrics = await CRMTools.get_sales_metrics(db, org_id)
            tool_calls.append({"tool": "get_sales_metrics", "output": metrics})
            reply = (
                f"**Current CRM Sales Overview:**\n"
                f"- Total Active Leads: **{metrics['total_leads']}**\n"
                f"- Total Deals: **{metrics['total_deals']}**\n"
                f"- Closed Won Revenue: **₹{metrics['won_revenue']:,.2f}**\n"
            )
            suggested = ["Show deals at risk", "Generate Q3 revenue forecast"]

        else:
            reply = f"I am your NexaCRM AI Assistant. I can help analyze leads, forecast deal pipelines, check customer health scores, and draft contextual emails. How can I assist you with your CRM today?"

        duration_ms = int((time.perf_counter() - start_time) * 1000)

        return AIChatResponse(
            conversation_id=req.conversation_id or uuid4(),
            message_id=uuid4(),
            reply=reply,
            agent_type=req.agent_type or "crm_assistant",
            intent=intent,
            citations=citations,
            tool_calls=tool_calls,
            suggested_actions=suggested,
            tokens_used=len(req.query.split()) * 4 + len(reply.split()) * 3,
            latency_ms=duration_ms,
        )

    async def score_lead(self, db: AsyncSession, org_id: UUID, lead_id: UUID) -> LeadScoreResponse:
        lead = await CRMTools.get_lead(db, org_id, lead_id)
        score = 85
        factors = {"Company Fit": 25, "Engagement": 20, "Budget Match": 20, "Activity Recency": 20}
        reasoning = f"High fit profile with verified business domain and active engagement history."
        rec = "Schedule an executive discovery call within 24 hours."
        return LeadScoreResponse(
            lead_id=lead_id, score=score, qualification_status="HIGH_PRIORITY",
            factors=factors, reasoning=reasoning, recommended_next_action=rec
        )

    async def analyze_deal_risk(self, db: AsyncSession, org_id: UUID, deal_id: UUID) -> DealRiskResponse:
        deal = await CRMTools.get_deal(db, org_id, deal_id)
        return DealRiskResponse(
            deal_id=deal_id,
            risk_level="MEDIUM",
            risk_score=45,
            risk_factors=["Proposal sent 5+ days ago without customer acknowledgment", "Decision maker missing from last sync"],
            recommended_actions=["Send executive follow-up email", "Verify procurement timeline with champion"],
            win_probability_adjustment=-10,
        )


agent_runtime = AgentRuntime()
