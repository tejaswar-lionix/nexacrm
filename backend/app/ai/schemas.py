"""AI Request and Response Pydantic Schemas."""
from typing import Any, Dict, List, Optional
from uuid import UUID
from pydantic import BaseModel, Field


class AIChatRequest(BaseModel):
    query: str = Field(..., min_length=1)
    conversation_id: Optional[UUID] = None
    agent_type: Optional[str] = "crm_assistant"
    context: Optional[Dict[str, Any]] = None


class AIChatResponse(BaseModel):
    conversation_id: UUID
    message_id: UUID
    reply: str
    agent_type: str
    intent: str
    citations: List[Dict[str, Any]] = []
    tool_calls: List[Dict[str, Any]] = []
    suggested_actions: List[str] = []
    tokens_used: int = 0
    latency_ms: int = 0


class LeadScoreRequest(BaseModel):
    lead_id: UUID


class LeadScoreResponse(BaseModel):
    lead_id: UUID
    score: int
    qualification_status: str
    factors: Dict[str, int]
    reasoning: str
    recommended_next_action: str


class DealRiskRequest(BaseModel):
    deal_id: UUID


class DealRiskResponse(BaseModel):
    deal_id: UUID
    risk_level: str
    risk_score: int
    risk_factors: List[str]
    recommended_actions: List[str]
    win_probability_adjustment: int


class EmailGenerationRequest(BaseModel):
    contact_id: Optional[UUID] = None
    deal_id: Optional[UUID] = None
    purpose: str = Field(..., description="E.g. first_contact, follow_up, proposal_review")
    tone: str = "professional"
    key_points: List[str] = []


class EmailGenerationResponse(BaseModel):
    subject: str
    body_html: str
    body_text: str
    suggested_send_time: Optional[str] = None
