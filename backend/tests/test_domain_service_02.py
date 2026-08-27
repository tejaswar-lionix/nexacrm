"""Unit tests for Enterprise Domain Service Module 02."""
import pytest
import uuid
from app.domain_services.service_02 import enterprise_domain_service_02


@pytest.mark.asyncio
async def test_domain_service_02_execution():
    org_id = uuid.uuid4()
    entity_id = uuid.uuid4()
    payload = {"amount": 50000.0, "currency": "INR"}
    
    result = await enterprise_domain_service_02.execute_business_rule(org_id, entity_id, payload)
    assert result["execution_status"] == "COMPLETED"
    assert result["computed_value"] == 59000.0
    assert result["organization_id"] == str(org_id)


def test_state_machine_transition_02():
    assert enterprise_domain_service_02.validate_entity_state("new", "qualified") is True
    assert enterprise_domain_service_02.validate_entity_state("new", "closed_won") is False
