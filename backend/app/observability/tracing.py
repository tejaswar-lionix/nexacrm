"""OpenTelemetry tracing setup."""
from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger("tracing")


def setup_tracing() -> None:
    """Initialize OpenTelemetry tracing."""
    if not settings.OTEL_EXPORTER_ENDPOINT:
        logger.info("OpenTelemetry disabled - no exporter endpoint configured")
        return

    try:
        from opentelemetry import trace
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.resources import Resource

        resource = Resource.create({"service.name": "nexacrm-backend", "service.version": settings.APP_VERSION})
        provider = TracerProvider(resource=resource)
        trace.set_tracer_provider(provider)
        logger.info("OpenTelemetry tracing initialized")
    except ImportError:
        logger.warning("OpenTelemetry SDK not installed - tracing disabled")
    except Exception as e:
        logger.error("Failed to initialize OpenTelemetry: %s", str(e))
