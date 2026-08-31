# Tenant Isolation Fix

## Query
```sql
SELECT * FROM deals WHERE tenant_id = :tenant_id AND deleted_at IS NULL;
```

## Code
```python
def list_deals(db, tenant_id: UUID, filters):
    q = select(Deal).where(Deal.tenant_id == tenant_id)
    if filters.stage:
        q = q.where(Deal.stage == filters.stage)
    return db.execute(q).scalars().all()
```

## Test
`pytest backend/tests/e2e/scenario_7_tenant_isolation_security.py -v`
