"""E2E Test: Security: Tenant A attempts access to Tenant B -> ACCESS DENIED."""

import pytest
import uuid
from app.security.tenant import validate_tenant_access
from app.core.exceptions import TenantIsolationError

def test_scenario_7_tenant_isolation():
    class MockRecord:
        def __init__(self, org_id):
            self.organization_id = org_id

    org_a = uuid.uuid4()
    org_b = uuid.uuid4()
    rec_a = MockRecord(org_a)

    validate_tenant_access(rec_a, org_a)  # Should pass
    with pytest.raises(TenantIsolationError):
        validate_tenant_access(rec_a, org_b)  # Must raise ACCESS DENIED

