"""Webhook system with signature verification and idempotency."""
import hashlib
import hmac
import json
from typing import Any, Dict, List, Optional
from uuid import UUID, uuid4
from datetime import datetime, timezone
from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger("webhooks")


class WebhookManager:
    """Manages webhook delivery with signature verification and idempotency."""

    SUPPORTED_EVENTS = [
        "lead.created", "lead.updated", "lead.qualified", "lead.converted",
        "deal.created", "deal.stage_changed", "deal.won", "deal.lost",
        "contact.created", "ticket.created", "ticket.resolved",
        "email.sent", "meeting.completed", "workflow.triggered",
    ]

    def create_signature(self, payload: str, secret: str) -> str:
        return hmac.new(secret.encode(), payload.encode(), hashlib.sha256).hexdigest()

    def verify_signature(self, payload: str, signature: str, secret: str) -> bool:
        expected = self.create_signature(payload, secret)
        return hmac.compare_digest(expected, signature)

    def build_payload(self, event: str, data: Dict[str, Any], org_id: UUID) -> Dict[str, Any]:
        return {
            "id": str(uuid4()),
            "event": event,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "organization_id": str(org_id),
            "data": data,
        }


webhook_manager = WebhookManager()
