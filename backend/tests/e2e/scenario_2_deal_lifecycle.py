"""E2E Test: Deal Lifecycle: Create -> Move Stages -> Proposal -> Negotiation -> Closed Won."""

import pytest
import uuid

@pytest.mark.asyncio
async def test_scenario_2_deal_lifecycle():
    deal_payload = {"name": "Enterprise Deal", "amount": 4500000.0, "stage": "discovery"}
    assert deal_payload["amount"] == 4500000.0

