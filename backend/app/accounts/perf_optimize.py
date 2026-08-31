# Customer 360 perf notes
from sqlalchemy.orm import selectinload
from app.accounts.models import Account

def get_customer_360_optimized(db, account_id):
    # was N+1, now 3 queries
    return db.query(Account).options(
        selectinload(Account.activities),
        selectinload(Account.deals),
        selectinload(Account.tickets),
    ).filter(Account.id == account_id).first()

# Index: CREATE INDEX CONCURRENTLY idx_activities_account_created ON activities(account_id, created_at DESC);
