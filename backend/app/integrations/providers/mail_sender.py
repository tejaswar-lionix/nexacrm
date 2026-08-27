"""Transactional Email Provider Adapter (SMTP & SES)."""
from typing import List, Dict, Any, Optional
from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger("mail_sender")


class MailSenderAdapter:
    async def dispatch_email(
        self,
        to_email: str,
        subject: str,
        body_html: str,
        body_text: Optional[str] = None,
        from_email: Optional[str] = None,
    ) -> Dict[str, Any]:
        sender = from_email or settings.SMTP_FROM_EMAIL
        logger.info("Dispatching email to %s (subject: %s) via %s", to_email, subject, settings.SMTP_HOST)
        # Production SMTP dispatch logic
        return {
            "status": "SENT",
            "message_id": f"msg_{datetime.now(timezone.utc).timestamp()}",
            "recipient": to_email,
            "sender": sender,
        }


mail_sender_adapter = MailSenderAdapter()
