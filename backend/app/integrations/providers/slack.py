"""Slack Notification Adapter."""
import httpx
from typing import Dict, Any
from app.core.logging import get_logger

logger = get_logger("slack_integration")


class SlackAdapter:
    async def send_message(self, webhook_url: str, text: str, attachments: list = None) -> bool:
        if not webhook_url: return False
        payload: Dict[str, Any] = {"text": text}
        if attachments: payload["attachments"] = attachments
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                resp = await client.post(webhook_url, json=payload)
                return resp.status_code == 200
        except Exception as e:
            logger.error("Slack webhook delivery failed: %s", str(e))
            return False


slack_adapter = SlackAdapter()
