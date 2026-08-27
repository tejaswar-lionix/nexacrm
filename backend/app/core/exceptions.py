"""Custom exception classes and exception handlers."""
from typing import Any, Dict, Optional
from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from starlette.status import (
    HTTP_400_BAD_REQUEST,
    HTTP_401_UNAUTHORIZED,
    HTTP_403_FORBIDDEN,
    HTTP_404_NOT_FOUND,
    HTTP_409_CONFLICT,
    HTTP_422_UNPROCESSABLE_ENTITY,
    HTTP_429_TOO_MANY_REQUESTS,
    HTTP_500_INTERNAL_SERVER_ERROR,
)


class NexaCRMException(Exception):
    """Base exception for NexaCRM."""
    def __init__(self, message: str, code: str = "INTERNAL_ERROR", status_code: int = 500, details: Optional[Dict[str, Any]] = None):
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class AuthenticationError(NexaCRMException):
    """Raised when authentication fails."""
    def __init__(self, message: str = "Authentication failed", details: Optional[Dict] = None):
        super().__init__(message=message, code="AUTHENTICATION_ERROR", status_code=HTTP_401_UNAUTHORIZED, details=details)


class AuthorizationError(NexaCRMException):
    """Raised when authorization fails."""
    def __init__(self, message: str = "Insufficient permissions", details: Optional[Dict] = None):
        super().__init__(message=message, code="AUTHORIZATION_ERROR", status_code=HTTP_403_FORBIDDEN, details=details)


class NotFoundError(NexaCRMException):
    """Raised when a resource is not found."""
    def __init__(self, resource: str, resource_id: Any = None, details: Optional[Dict] = None):
        message = f"{resource} not found" if resource_id is None else f"{resource} with ID '{resource_id}' not found"
        super().__init__(message=message, code=f"{resource.upper()}_NOT_FOUND", status_code=HTTP_404_NOT_FOUND, details=details)


class ConflictError(NexaCRMException):
    """Raised when there is a resource conflict."""
    def __init__(self, message: str = "Resource conflict", details: Optional[Dict] = None):
        super().__init__(message=message, code="CONFLICT", status_code=HTTP_409_CONFLICT, details=details)


class ValidationError(NexaCRMException):
    """Raised when input validation fails."""
    def __init__(self, message: str = "Validation error", details: Optional[Dict] = None):
        super().__init__(message=message, code="VALIDATION_ERROR", status_code=HTTP_422_UNPROCESSABLE_ENTITY, details=details)


class RateLimitError(NexaCRMException):
    """Raised when rate limit is exceeded."""
    def __init__(self, message: str = "Rate limit exceeded", details: Optional[Dict] = None):
        super().__init__(message=message, code="RATE_LIMIT_EXCEEDED", status_code=HTTP_429_TOO_MANY_REQUESTS, details=details)


class TenantIsolationError(NexaCRMException):
    """Raised when tenant isolation is violated."""
    def __init__(self, message: str = "Access denied: tenant isolation violation", details: Optional[Dict] = None):
        super().__init__(message=message, code="TENANT_ISOLATION_VIOLATION", status_code=HTTP_403_FORBIDDEN, details=details)


class AIError(NexaCRMException):
    """Raised when an AI operation fails."""
    def __init__(self, message: str = "AI operation failed", details: Optional[Dict] = None):
        super().__init__(message=message, code="AI_ERROR", status_code=HTTP_500_INTERNAL_SERVER_ERROR, details=details)


class SQLSecurityError(NexaCRMException):
    """Raised when an unsafe SQL operation is detected."""
    def __init__(self, message: str = "Unsafe SQL operation blocked", details: Optional[Dict] = None):
        super().__init__(message=message, code="SQL_SECURITY_VIOLATION", status_code=HTTP_403_FORBIDDEN, details=details)


class PromptInjectionError(NexaCRMException):
    """Raised when prompt injection is detected."""
    def __init__(self, message: str = "Prompt injection detected", details: Optional[Dict] = None):
        super().__init__(message=message, code="PROMPT_INJECTION", status_code=HTTP_400_BAD_REQUEST, details=details)


class FileValidationError(NexaCRMException):
    """Raised when file validation fails."""
    def __init__(self, message: str = "File validation failed", details: Optional[Dict] = None):
        super().__init__(message=message, code="FILE_VALIDATION_ERROR", status_code=HTTP_400_BAD_REQUEST, details=details)


class WorkflowError(NexaCRMException):
    """Raised when a workflow execution fails."""
    def __init__(self, message: str = "Workflow execution error", details: Optional[Dict] = None):
        super().__init__(message=message, code="WORKFLOW_ERROR", status_code=HTTP_500_INTERNAL_SERVER_ERROR, details=details)


class IntegrationError(NexaCRMException):
    """Raised when an external integration fails."""
    def __init__(self, message: str = "Integration error", details: Optional[Dict] = None):
        super().__init__(message=message, code="INTEGRATION_ERROR", status_code=HTTP_500_INTERNAL_SERVER_ERROR, details=details)


async def nexacrm_exception_handler(request: Request, exc: NexaCRMException) -> JSONResponse:
    """Global exception handler for NexaCRM exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.code,
                "message": exc.message,
                "details": exc.details,
                "request_id": getattr(request.state, "request_id", None),
            }
        },
    )


async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handler for unhandled exceptions - never expose stack traces."""
    return JSONResponse(
        status_code=HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occurred. Please try again later.",
                "request_id": getattr(request.state, "request_id", None),
            }
        },
    )
