"""Deal Velocity & Win Probability Calculators."""
from typing import Any, Dict, List, Optional
from datetime import datetime, timezone, date
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func
from app.deals.models import Deal


class DealVelocityCalculator:
    """Analyzes sales cycle duration, stage dwell times, and velocity metrics."""

    async def calculate_pipeline_velocity(self, db: AsyncSession, org_id: UUID) -> Dict[str, Any]:
        """
        Sales Velocity Formula: V = (Deals * Win_Rate * Avg_Deal_Size) / Sales_Cycle_Days
        """
        won_deals = (await db.execute(
            select(Deal).where(and_(Deal.organization_id == org_id, Deal.is_won == True, Deal.is_deleted == False))
        )).scalars().all()

        total_closed = (await db.execute(
            select(func.count()).select_from(Deal).where(and_(Deal.organization_id == org_id, Deal.is_closed == True, Deal.is_deleted == False))
        )).scalar() or 0

        total_open = (await db.execute(
            select(func.count()).select_from(Deal).where(and_(Deal.organization_id == org_id, Deal.is_closed == False, Deal.is_deleted == False))
        )).scalar() or 0

        win_rate = (len(won_deals) / total_closed * 100) if total_closed > 0 else 35.0
        avg_deal_size = (sum(d.amount for d in won_deals) / len(won_deals)) if won_deals else 1_500_000.0

        # Cycle duration calculation
        durations = []
        for d in won_deals:
            if d.created_at and d.actual_close_date:
                start_d = d.created_at.date() if isinstance(d.created_at, datetime) else d.created_at
                days = (d.actual_close_date - start_d).days
                if days > 0: durations.append(days)
        
        avg_cycle_days = (sum(durations) / len(durations)) if durations else 45.0
        daily_velocity = (total_open * (win_rate / 100) * avg_deal_size) / max(avg_cycle_days, 1.0)

        return {
            "open_opportunities": total_open,
            "win_rate_percentage": round(win_rate, 1),
            "average_deal_size": round(avg_deal_size, 2),
            "average_sales_cycle_days": round(avg_cycle_days, 1),
            "estimated_daily_revenue_velocity": round(daily_velocity, 2),
            "estimated_monthly_run_rate": round(daily_velocity * 30, 2),
        }


deal_velocity_calculator = DealVelocityCalculator()
