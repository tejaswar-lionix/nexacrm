"""Domain event bus for CRM events."""
import asyncio
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Coroutine, Dict, List, Optional
from uuid import UUID, uuid4
from app.core.logging import get_logger

logger = get_logger("events")


@dataclass
class DomainEvent:
    """Base class for all domain events."""
    event_id: UUID = field(default_factory=uuid4)
    event_type: str = ""
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    organization_id: Optional[UUID] = None
    user_id: Optional[UUID] = None
    entity_type: str = ""
    entity_id: Optional[UUID] = None
    data: Dict[str, Any] = field(default_factory=dict)


# Specific event types
class LeadCreated(DomainEvent):
    event_type: str = "lead.created"
    entity_type: str = "lead"

class LeadUpdated(DomainEvent):
    event_type: str = "lead.updated"
    entity_type: str = "lead"

class LeadQualified(DomainEvent):
    event_type: str = "lead.qualified"
    entity_type: str = "lead"

class LeadConverted(DomainEvent):
    event_type: str = "lead.converted"
    entity_type: str = "lead"

class LeadLost(DomainEvent):
    event_type: str = "lead.lost"
    entity_type: str = "lead"

class ContactCreated(DomainEvent):
    event_type: str = "contact.created"
    entity_type: str = "contact"

class AccountCreated(DomainEvent):
    event_type: str = "account.created"
    entity_type: str = "account"

class DealCreated(DomainEvent):
    event_type: str = "deal.created"
    entity_type: str = "deal"

class DealStageChanged(DomainEvent):
    event_type: str = "deal.stage_changed"
    entity_type: str = "deal"

class DealWon(DomainEvent):
    event_type: str = "deal.won"
    entity_type: str = "deal"

class DealLost(DomainEvent):
    event_type: str = "deal.lost"
    entity_type: str = "deal"

class TicketCreated(DomainEvent):
    event_type: str = "ticket.created"
    entity_type: str = "ticket"

class TicketResolved(DomainEvent):
    event_type: str = "ticket.resolved"
    entity_type: str = "ticket"

class EmailSent(DomainEvent):
    event_type: str = "email.sent"
    entity_type: str = "email"

class MeetingCompleted(DomainEvent):
    event_type: str = "meeting.completed"
    entity_type: str = "meeting"

class WorkflowTriggered(DomainEvent):
    event_type: str = "workflow.triggered"
    entity_type: str = "workflow"

class TaskCreated(DomainEvent):
    event_type: str = "task.created"
    entity_type: str = "task"

class CampaignLaunched(DomainEvent):
    event_type: str = "campaign.launched"
    entity_type: str = "campaign"

class DocumentUploaded(DomainEvent):
    event_type: str = "document.uploaded"
    entity_type: str = "document"


EventHandler = Callable[[DomainEvent], Coroutine[Any, Any, None]]


class EventBus:
    """In-process domain event bus with async handler support."""

    def __init__(self):
        self._handlers: Dict[str, List[EventHandler]] = {}
        self._global_handlers: List[EventHandler] = []

    def subscribe(self, event_type: str, handler: EventHandler) -> None:
        """Subscribe a handler to a specific event type."""
        if event_type not in self._handlers:
            self._handlers[event_type] = []
        self._handlers[event_type].append(handler)
        logger.debug("Subscribed handler %s to event %s", handler.__name__, event_type)

    def subscribe_all(self, handler: EventHandler) -> None:
        """Subscribe a handler to all events."""
        self._global_handlers.append(handler)

    async def publish(self, event: DomainEvent) -> None:
        """Publish an event to all subscribed handlers."""
        event_type = event.event_type
        handlers = self._handlers.get(event_type, []) + self._global_handlers
        logger.info("Publishing event %s (id=%s, entity=%s)", event_type, event.event_id, event.entity_id)

        for handler in handlers:
            try:
                await handler(event)
            except Exception as e:
                logger.error("Event handler %s failed for %s: %s", handler.__name__, event_type, str(e))

    async def publish_many(self, events: List[DomainEvent]) -> None:
        """Publish multiple events."""
        for event in events:
            await self.publish(event)


# Singleton event bus instance
event_bus = EventBus()
