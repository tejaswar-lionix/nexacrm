"""NexaCRM FastAPI Application Entry Point."""
from contextlib import asynccontextmanager
from typing import AsyncGenerator
from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.logging import setup_logging, get_logger
from app.core.middleware import RequestContextMiddleware, SecurityHeadersMiddleware
from app.core.exceptions import (
    NexaCRMException,
    nexacrm_exception_handler,
    unhandled_exception_handler,
)
from app.api.v1.router import api_router

setup_logging(level="DEBUG" if settings.DEBUG else "INFO")
logger = get_logger("main")


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Lifespan context manager for startup and shutdown events."""
    logger.info(
        "=== %s v%s Initializing in %s mode ===",
        settings.APP_NAME,
        settings.APP_VERSION,
        settings.ENVIRONMENT,
    )
    # Database connection ping / init
    try:
        from app.database.session import engine
        async with engine.connect() as conn:
            logger.info("Database connection verified successfully.")
    except Exception as e:
        logger.warning("Database startup check skipped/failed: %s", str(e))

    yield

    logger.info("=== %s Shutting Down ===", settings.APP_NAME)
    try:
        from app.database.session import engine
        await engine.dispose()
        logger.info("Database engine connections disposed.")
    except Exception as e:
        logger.warning("Error disposing engine: %s", str(e))


app = FastAPI(
    title=f"{settings.APP_NAME} Platform API",
    version=settings.APP_VERSION,
    description="Enterprise CRM & AI-Powered Business Automation Platform API",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/api/v1/openapi.json",
    lifespan=lifespan,
)

# Exception Handlers
app.add_exception_handler(NexaCRMException, nexacrm_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)

# Middlewares
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(RequestContextMiddleware)

# Master API Router Mount
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/", tags=["Root"])
async def root():
    """Root platform health ping."""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "ONLINE",
        "docs": "/docs",
        "redoc": "/redoc",
        "api_v1": settings.API_V1_STR,
    }


@app.get("/metrics", tags=["Observability"])
async def prometheus_metrics():
    """Prometheus metrics endpoint."""
    try:
        from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
        from fastapi.responses import Response
        return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
    except Exception:
        return {"status": "metrics_unavailable"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.APP_HOST, port=settings.APP_PORT, reload=settings.DEBUG)
