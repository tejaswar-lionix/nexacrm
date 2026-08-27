"""Global CRM search endpoint."""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.auth.dependencies import get_current_user
from app.users.models import User
from app.search.service import search_service
from app.core.responses import success_response

router = APIRouter()


@router.get("", summary="Global Search")
async def global_search(
    q: str = Query(..., min_length=1, description="Search query string"),
    types: Optional[List[str]] = Query(None, description="Entity filters: leads, contacts, accounts, deals, tasks"),
    limit: int = Query(20, ge=1, le=50),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    results = await search_service.global_search(db, user.organization_id, q, entity_types=types, limit=limit)
    return success_response(results)
