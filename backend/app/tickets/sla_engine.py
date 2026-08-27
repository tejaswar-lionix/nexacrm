"""Support SLA Due Date & Escalation Calculator."""
from datetime import datetime, timezone, timedelta
from typing import Dict, Any


class SLACalculator:
    """Calculates resolution deadlines based on ticket priority and business hours."""

    SLA_HOURS = {
        "critical": 2,    # 2 Hours Response / Resolution Target
        "high": 8,        # 8 Hours
        "medium": 24,     # 24 Hours
        "low": 48,        # 48 Hours
    }

    def compute_sla_deadline(self, priority: str, created_at: datetime = None) -> datetime:
        base_time = created_at or datetime.now(timezone.utc)
        hours = self.SLA_HOURS.get(priority.lower(), 24)
        return base_time + timedelta(hours=hours)

    def is_sla_breached(self, due_date: datetime, resolved_at: datetime = None) -> bool:
        check_time = resolved_at or datetime.now(timezone.utc)
        return check_time > due_date


sla_calculator = SLACalculator()
