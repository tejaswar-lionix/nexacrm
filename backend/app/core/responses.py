"""Standardized API response models."""
from datetime import datetime, timezone
from typing import Any, Dict, Generic, List, Optional, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")


class MetaInfo(BaseModel):
    """Response metadata."""
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    request_id: Optional[str] = None
    execution_time_ms: Optional[float] = None


class PaginationInfo(BaseModel):
    """Pagination metadata."""
    page: int = 1
    page_size: int = 20
    total_items: int = 0
    total_pages: int = 0
    has_next: bool = False
    has_previous: bool = False


class APIResponse(BaseModel):
    """Standard API response wrapper."""
    success: bool = True
    data: Any = None
    meta: MetaInfo = Field(default_factory=MetaInfo)
    error: Optional[Dict[str, Any]] = None


class PaginatedResponse(BaseModel):
    """Paginated API response wrapper."""
    success: bool = True
    data: List[Any] = []
    pagination: PaginationInfo = Field(default_factory=PaginationInfo)
    meta: MetaInfo = Field(default_factory=MetaInfo)
    error: Optional[Dict[str, Any]] = None


def success_response(data: Any, meta: Optional[MetaInfo] = None) -> Dict[str, Any]:
    """Create a success response."""
    return {
        "success": True,
        "data": data,
        "meta": (meta or MetaInfo()).model_dump(),
        "error": None,
    }


def paginated_response(
    data: List[Any],
    total: int,
    page: int = 1,
    page_size: int = 20,
    meta: Optional[MetaInfo] = None,
) -> Dict[str, Any]:
    """Create a paginated success response."""
    total_pages = max(1, (total + page_size - 1) // page_size)
    return {
        "success": True,
        "data": data,
        "pagination": {
            "page": page,
            "page_size": page_size,
            "total_items": total,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_previous": page > 1,
        },
        "meta": (meta or MetaInfo()).model_dump(),
        "error": None,
    }


def error_response(code: str, message: str, details: Optional[Dict] = None, request_id: Optional[str] = None) -> Dict[str, Any]:
    """Create an error response."""
    return {
        "success": False,
        "data": None,
        "meta": MetaInfo(request_id=request_id).model_dump(),
        "error": {
            "code": code,
            "message": message,
            "details": details or {},
        },
    }
