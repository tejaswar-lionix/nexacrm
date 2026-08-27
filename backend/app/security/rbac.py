"""Role-Based Access Control (RBAC) implementation."""
from typing import Dict, Set, List
from functools import wraps
from fastapi import Depends
from app.core.constants import UserRole
from app.core.exceptions import AuthorizationError
from app.security.permissions import Permission
from app.auth.dependencies import get_current_user
from app.users.models import User
from app.core.logging import get_logger

logger = get_logger("rbac")

# Role -> Permissions mapping
ROLE_PERMISSIONS: Dict[str, Set[Permission]] = {
    UserRole.SUPER_ADMIN: set(Permission),  # All permissions

    UserRole.ORG_ADMIN: {
        # Full CRM access
        Permission.LEAD_READ, Permission.LEAD_CREATE, Permission.LEAD_UPDATE, Permission.LEAD_DELETE,
        Permission.LEAD_ASSIGN, Permission.LEAD_IMPORT, Permission.LEAD_EXPORT, Permission.LEAD_BULK, Permission.LEAD_CONVERT,
        Permission.CONTACT_READ, Permission.CONTACT_CREATE, Permission.CONTACT_UPDATE, Permission.CONTACT_DELETE,
        Permission.CONTACT_MERGE, Permission.CONTACT_IMPORT, Permission.CONTACT_EXPORT,
        Permission.ACCOUNT_READ, Permission.ACCOUNT_CREATE, Permission.ACCOUNT_UPDATE, Permission.ACCOUNT_DELETE, Permission.ACCOUNT_EXPORT,
        Permission.DEAL_READ, Permission.DEAL_CREATE, Permission.DEAL_UPDATE, Permission.DEAL_DELETE, Permission.DEAL_ASSIGN, Permission.DEAL_EXPORT,
        Permission.PIPELINE_READ, Permission.PIPELINE_CREATE, Permission.PIPELINE_UPDATE, Permission.PIPELINE_DELETE,
        Permission.ACTIVITY_READ, Permission.ACTIVITY_CREATE, Permission.ACTIVITY_UPDATE, Permission.ACTIVITY_DELETE,
        Permission.TASK_READ, Permission.TASK_CREATE, Permission.TASK_UPDATE, Permission.TASK_DELETE, Permission.TASK_ASSIGN,
        Permission.EMAIL_READ, Permission.EMAIL_CREATE, Permission.EMAIL_SEND, Permission.EMAIL_DELETE, Permission.EMAIL_TEMPLATE_MANAGE,
        Permission.CAMPAIGN_READ, Permission.CAMPAIGN_CREATE, Permission.CAMPAIGN_UPDATE, Permission.CAMPAIGN_DELETE, Permission.CAMPAIGN_LAUNCH,
        Permission.WORKFLOW_READ, Permission.WORKFLOW_CREATE, Permission.WORKFLOW_UPDATE, Permission.WORKFLOW_DELETE, Permission.WORKFLOW_EXECUTE,
        Permission.TICKET_READ, Permission.TICKET_CREATE, Permission.TICKET_UPDATE, Permission.TICKET_DELETE, Permission.TICKET_ASSIGN,
        Permission.DOCUMENT_READ, Permission.DOCUMENT_CREATE, Permission.DOCUMENT_UPDATE, Permission.DOCUMENT_DELETE, Permission.DOCUMENT_DOWNLOAD,
        Permission.ANALYTICS_READ, Permission.ANALYTICS_EXPORT, Permission.REPORT_READ, Permission.REPORT_CREATE, Permission.REPORT_DELETE,
        Permission.FORECAST_READ, Permission.FORECAST_CREATE,
        Permission.AI_CHAT, Permission.AI_INSIGHTS, Permission.AI_QUERY, Permission.AI_EMAIL,
        Permission.SEARCH_GLOBAL, Permission.NOTIFICATION_READ, Permission.NOTIFICATION_MANAGE,
        Permission.AUDIT_READ,
        Permission.USER_READ, Permission.USER_CREATE, Permission.USER_UPDATE, Permission.USER_DELETE, Permission.USER_INVITE,
        Permission.ORG_READ, Permission.ORG_UPDATE, Permission.ORG_MANAGE,
        Permission.TEAM_READ, Permission.TEAM_CREATE, Permission.TEAM_UPDATE, Permission.TEAM_DELETE,
        Permission.API_KEY_READ, Permission.API_KEY_CREATE, Permission.API_KEY_DELETE,
        Permission.INTEGRATION_READ, Permission.INTEGRATION_MANAGE,
        Permission.SETTINGS_READ, Permission.SETTINGS_UPDATE,
    },

    UserRole.SALES_MANAGER: {
        Permission.LEAD_READ, Permission.LEAD_CREATE, Permission.LEAD_UPDATE, Permission.LEAD_ASSIGN,
        Permission.LEAD_IMPORT, Permission.LEAD_EXPORT, Permission.LEAD_BULK, Permission.LEAD_CONVERT,
        Permission.CONTACT_READ, Permission.CONTACT_CREATE, Permission.CONTACT_UPDATE, Permission.CONTACT_EXPORT,
        Permission.ACCOUNT_READ, Permission.ACCOUNT_CREATE, Permission.ACCOUNT_UPDATE, Permission.ACCOUNT_EXPORT,
        Permission.DEAL_READ, Permission.DEAL_CREATE, Permission.DEAL_UPDATE, Permission.DEAL_ASSIGN, Permission.DEAL_EXPORT,
        Permission.PIPELINE_READ, Permission.PIPELINE_CREATE, Permission.PIPELINE_UPDATE,
        Permission.ACTIVITY_READ, Permission.ACTIVITY_CREATE, Permission.ACTIVITY_UPDATE,
        Permission.TASK_READ, Permission.TASK_CREATE, Permission.TASK_UPDATE, Permission.TASK_ASSIGN,
        Permission.EMAIL_READ, Permission.EMAIL_CREATE, Permission.EMAIL_SEND, Permission.EMAIL_TEMPLATE_MANAGE,
        Permission.CAMPAIGN_READ, Permission.CAMPAIGN_CREATE, Permission.CAMPAIGN_UPDATE,
        Permission.TICKET_READ, Permission.TICKET_CREATE, Permission.TICKET_UPDATE,
        Permission.DOCUMENT_READ, Permission.DOCUMENT_CREATE, Permission.DOCUMENT_DOWNLOAD,
        Permission.ANALYTICS_READ, Permission.ANALYTICS_EXPORT, Permission.REPORT_READ, Permission.REPORT_CREATE,
        Permission.FORECAST_READ, Permission.FORECAST_CREATE,
        Permission.AI_CHAT, Permission.AI_INSIGHTS, Permission.AI_QUERY, Permission.AI_EMAIL,
        Permission.SEARCH_GLOBAL, Permission.NOTIFICATION_READ,
        Permission.TEAM_READ, Permission.TEAM_UPDATE,
        Permission.USER_READ,
    },

    UserRole.SALES_REP: {
        Permission.LEAD_READ, Permission.LEAD_CREATE, Permission.LEAD_UPDATE, Permission.LEAD_CONVERT,
        Permission.CONTACT_READ, Permission.CONTACT_CREATE, Permission.CONTACT_UPDATE,
        Permission.ACCOUNT_READ, Permission.ACCOUNT_CREATE, Permission.ACCOUNT_UPDATE,
        Permission.DEAL_READ, Permission.DEAL_CREATE, Permission.DEAL_UPDATE,
        Permission.PIPELINE_READ,
        Permission.ACTIVITY_READ, Permission.ACTIVITY_CREATE, Permission.ACTIVITY_UPDATE,
        Permission.TASK_READ, Permission.TASK_CREATE, Permission.TASK_UPDATE,
        Permission.EMAIL_READ, Permission.EMAIL_CREATE, Permission.EMAIL_SEND,
        Permission.TICKET_READ, Permission.TICKET_CREATE,
        Permission.DOCUMENT_READ, Permission.DOCUMENT_CREATE, Permission.DOCUMENT_DOWNLOAD,
        Permission.ANALYTICS_READ, Permission.REPORT_READ,
        Permission.FORECAST_READ,
        Permission.AI_CHAT, Permission.AI_INSIGHTS, Permission.AI_EMAIL,
        Permission.SEARCH_GLOBAL, Permission.NOTIFICATION_READ,
    },

    UserRole.MARKETING_MANAGER: {
        Permission.LEAD_READ, Permission.LEAD_CREATE, Permission.LEAD_UPDATE, Permission.LEAD_IMPORT, Permission.LEAD_EXPORT,
        Permission.CONTACT_READ, Permission.CONTACT_CREATE, Permission.CONTACT_UPDATE, Permission.CONTACT_IMPORT, Permission.CONTACT_EXPORT,
        Permission.ACCOUNT_READ,
        Permission.CAMPAIGN_READ, Permission.CAMPAIGN_CREATE, Permission.CAMPAIGN_UPDATE, Permission.CAMPAIGN_DELETE, Permission.CAMPAIGN_LAUNCH,
        Permission.EMAIL_READ, Permission.EMAIL_CREATE, Permission.EMAIL_SEND, Permission.EMAIL_TEMPLATE_MANAGE,
        Permission.DOCUMENT_READ, Permission.DOCUMENT_CREATE, Permission.DOCUMENT_DOWNLOAD,
        Permission.ANALYTICS_READ, Permission.REPORT_READ, Permission.REPORT_CREATE,
        Permission.AI_CHAT, Permission.AI_INSIGHTS,
        Permission.SEARCH_GLOBAL, Permission.NOTIFICATION_READ,
    },

    UserRole.SUPPORT_AGENT: {
        Permission.CONTACT_READ, Permission.CONTACT_UPDATE,
        Permission.ACCOUNT_READ,
        Permission.TICKET_READ, Permission.TICKET_CREATE, Permission.TICKET_UPDATE,
        Permission.ACTIVITY_READ, Permission.ACTIVITY_CREATE,
        Permission.TASK_READ, Permission.TASK_CREATE, Permission.TASK_UPDATE,
        Permission.EMAIL_READ, Permission.EMAIL_CREATE, Permission.EMAIL_SEND,
        Permission.DOCUMENT_READ, Permission.DOCUMENT_DOWNLOAD,
        Permission.AI_CHAT,
        Permission.SEARCH_GLOBAL, Permission.NOTIFICATION_READ,
    },

    UserRole.ANALYST: {
        Permission.LEAD_READ, Permission.LEAD_EXPORT,
        Permission.CONTACT_READ, Permission.CONTACT_EXPORT,
        Permission.ACCOUNT_READ, Permission.ACCOUNT_EXPORT,
        Permission.DEAL_READ, Permission.DEAL_EXPORT,
        Permission.PIPELINE_READ,
        Permission.ACTIVITY_READ,
        Permission.CAMPAIGN_READ,
        Permission.TICKET_READ,
        Permission.ANALYTICS_READ, Permission.ANALYTICS_EXPORT,
        Permission.REPORT_READ, Permission.REPORT_CREATE, Permission.REPORT_DELETE,
        Permission.FORECAST_READ, Permission.FORECAST_CREATE,
        Permission.AI_CHAT, Permission.AI_INSIGHTS, Permission.AI_QUERY,
        Permission.SEARCH_GLOBAL, Permission.NOTIFICATION_READ,
    },

    UserRole.VIEWER: {
        Permission.LEAD_READ,
        Permission.CONTACT_READ,
        Permission.ACCOUNT_READ,
        Permission.DEAL_READ,
        Permission.PIPELINE_READ,
        Permission.ACTIVITY_READ,
        Permission.CAMPAIGN_READ,
        Permission.TICKET_READ,
        Permission.ANALYTICS_READ,
        Permission.REPORT_READ,
        Permission.FORECAST_READ,
        Permission.SEARCH_GLOBAL,
        Permission.NOTIFICATION_READ,
    },
}


def get_user_permissions(role: str) -> Set[Permission]:
    """Get all permissions for a given role."""
    return ROLE_PERMISSIONS.get(role, set())


def has_permission(user_role: str, required_permission: Permission) -> bool:
    """Check if a role has a specific permission."""
    permissions = get_user_permissions(user_role)
    return required_permission in permissions


def require_permission(*required_permissions: Permission):
    """FastAPI dependency that checks if the current user has the required permission(s)."""
    async def permission_checker(user: User = Depends(get_current_user)):
        user_perms = get_user_permissions(user.role)
        for perm in required_permissions:
            if perm not in user_perms:
                logger.warning(
                    "Permission denied: user=%s role=%s required=%s",
                    user.email, user.role, perm.value,
                )
                raise AuthorizationError(
                    f"Permission '{perm.value}' is required for this action",
                    details={"required_permission": perm.value, "user_role": user.role},
                )
        return user
    return permission_checker


def require_any_permission(*required_permissions: Permission):
    """FastAPI dependency that checks if the current user has ANY of the required permissions."""
    async def permission_checker(user: User = Depends(get_current_user)):
        user_perms = get_user_permissions(user.role)
        if not any(perm in user_perms for perm in required_permissions):
            raise AuthorizationError(
                "You do not have sufficient permissions for this action",
                details={"required_any": [p.value for p in required_permissions], "user_role": user.role},
            )
        return user
    return permission_checker
