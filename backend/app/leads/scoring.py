"""Explainable Lead Scoring Engine."""
from typing import Any, Dict, List, Optional
from uuid import UUID
from app.leads.models import Lead


class LeadScoringEngine:
    """Calculates multidimensional explainable scores for CRM leads."""

    TIER_WEIGHTS = {
        "enterprise": 35,
        "mid_market": 25,
        "smb": 15,
        "startup": 10,
    }

    INDUSTRY_MULTIPLIERS = {
        "Software & AI Services": 1.25,
        "Financial Services": 1.20,
        "Healthcare IT": 1.15,
        "E-Commerce & Retail": 1.10,
        "Manufacturing": 0.95,
        "Education": 0.90,
    }

    SOURCE_SCORES = {
        "referral": 25,
        "website": 20,
        "linkedin": 18,
        "event": 15,
        "webinar": 15,
        "campaign": 12,
        "cold_outreach": 8,
        "advertisement": 10,
        "partner": 22,
        "manual": 5,
        "api": 10,
    }

    def evaluate_lead(self, lead: Lead) -> Dict[str, Any]:
        """Compute score breakdown and next-best-action recommendation."""
        score = 0
        factors: Dict[str, int] = {}
        deductions: List[str] = []

        # 1. Profile Completeness Factor (Max 20)
        profile_score = 0
        if lead.email and "@" in lead.email: profile_score += 5
        if lead.phone or lead.mobile: profile_score += 5
        if lead.job_title: profile_score += 5
        if lead.company_name: profile_score += 5
        factors["Profile Completeness"] = profile_score
        score += profile_score

        # 2. Source Quality (Max 25)
        source_val = self.SOURCE_SCORES.get(lead.source or "manual", 5)
        factors["Lead Source Quality"] = source_val
        score += source_val

        # 3. Company Fit & Revenue (Max 25)
        fit_score = 10
        if lead.annual_revenue:
            if lead.annual_revenue >= 100_000_000: # 10 Cr+
                fit_score = 25
            elif lead.annual_revenue >= 10_000_000: # 1 Cr+
                fit_score = 20
            elif lead.annual_revenue >= 1_000_000:
                fit_score = 15
        elif lead.employee_count:
            if lead.employee_count >= 500: fit_score = 25
            elif lead.employee_count >= 100: fit_score = 20
            elif lead.employee_count >= 20: fit_score = 15
        
        industry_mult = self.INDUSTRY_MULTIPLIERS.get(lead.industry or "", 1.0)
        fit_score = int(fit_score * industry_mult)
        factors["Company Scale & Fit"] = min(fit_score, 25)
        score += factors["Company Scale & Fit"]

        # 4. Engagement & Activity History (Max 30)
        activity_score = 0
        if lead.email_count > 0: activity_score += min(lead.email_count * 3, 10)
        if lead.call_count > 0: activity_score += min(lead.call_count * 5, 10)
        if lead.meeting_count > 0: activity_score += min(lead.meeting_count * 10, 10)
        factors["Engagement History"] = min(activity_score, 30)
        score += factors["Engagement History"]

        # Final Score normalization
        final_score = max(0, min(100, score))
        
        # Qualification Classification
        if final_score >= 80:
            classification = "HOT_MQL"
            next_action = "Schedule Executive Discovery Meeting within 24 Hours"
        elif final_score >= 60:
            classification = "WARM_PROSPECT"
            next_action = "Send Product Overview & Architecture Deck"
        elif final_score >= 40:
            classification = "NURTURING"
            next_action = "Enroll in Automated Educational Email Campaign"
        else:
            classification = "COLD_LEAD"
            next_action = "Verify Contact Data & Re-evaluate Source"

        return {
            "score": final_score,
            "classification": classification,
            "factors": factors,
            "recommended_next_action": next_action,
        }


lead_scoring_engine = LeadScoringEngine()
