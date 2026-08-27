"""Multi-Touch Revenue Attribution Modeling Engine."""
from typing import Any, Dict, List, Optional
from uuid import UUID
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from app.campaigns.models import Campaign
from app.deals.models import Deal


class AttributionEngine:
    """Computes First-Touch, Last-Touch, Linear, and Time-Decay Campaign ROI."""

    def compute_linear_attribution(self, deal_amount: float, touchpoints: List[str]) -> Dict[str, float]:
        if not touchpoints:
            return {}
        share = deal_amount / len(touchpoints)
        return {tp: round(share, 2) for tp in touchpoints}

    def compute_first_touch_attribution(self, deal_amount: float, touchpoints: List[str]) -> Dict[str, float]:
        if not touchpoints: return {}
        res = {tp: 0.0 for tp in touchpoints}
        res[touchpoints[0]] = deal_amount
        return res

    def compute_last_touch_attribution(self, deal_amount: float, touchpoints: List[str]) -> Dict[str, float]:
        if not touchpoints: return {}
        res = {tp: 0.0 for tp in touchpoints}
        res[touchpoints[-1]] = deal_amount
        return res

    def calculate_roi(self, campaign: Campaign) -> Dict[str, Any]:
        spend = campaign.actual_cost or campaign.budget or 1.0
        revenue = campaign.revenue_generated or 0.0
        net_profit = revenue - spend
        roi_percent = (net_profit / spend * 100) if spend > 0 else 0.0

        return {
            "campaign_id": str(campaign.id),
            "total_spend": spend,
            "generated_revenue": revenue,
            "net_roi_percentage": round(roi_percent, 2),
            "cost_per_acquisition": round(spend / max(campaign.total_conversions, 1), 2),
        }


attribution_engine = AttributionEngine()
