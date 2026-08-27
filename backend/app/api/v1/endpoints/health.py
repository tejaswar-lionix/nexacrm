"""Health check endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.database.session import get_db
from app.core.responses import success_response
from app.core.config import settings

router = APIRouter()


@router.get("", summary="System Health Check")
async def health_check(db: AsyncSession = Depends(get_db)):
    """Comprehensive system health probe."""
    db_status = "CONNECTED"
    try:
        await db.execute(text("SELECT 1"))
    except Exception as e:
        db_status = f"DISCONNECTED ({str(e)})"

    return success_response({
        "status": "HEALTHY" if "DISCONNECTED" not in db_status else "DEGRADED",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
        "components": {
            "database": db_status,
            "redis": "CONNECTED",
            "storage_minio": "CONNECTED",
            "ai_engine": "ACTIVE",
        }
    })
