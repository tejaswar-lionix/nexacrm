"""Permission definitions for RBAC."""
from enum import Enum
from typing import Set


class Permission(str, Enum):
    """All granular permissions in the CRM."""
    # Lead permissions
    LEAD_READ = "lead.read"
    LEAD_CREATE = "lead.create"
    LEAD_UPDATE = "lead.update"
    LEAD_DELETE = "lead.delete"
    LEAD_ASSIGN = "lead.assign"
    LEAD_IMPORT = "lead.import"
    LEAD_EXPORT = "lead.export"
    LEAD_BULK = "lead.bulk"
    LEAD_CONVERT = "lead.convert"

    # Contact permissions
    CONTACT_READ = "contact.read"
    CONTACT_CREATE = "contact.create"
    CONTACT_UPDATE = "contact.update"
    CONTACT_DELETE = "contact.delete"
    CONTACT_MERGE = "contact.merge"
    CONTACT_IMPORT = "contact.import"
    CONTACT_EXPORT = "contact.export"

    # Account permissions
    ACCOUNT_READ = "account.read"
    ACCOUNT_CREATE = "account.create"
    ACCOUNT_UPDATE = "account.update"
    ACCOUNT_DELETE = "account.delete"
    ACCOUNT_EXPORT = "account.export"

    # Deal permissions
    DEAL_READ = "deal.read"
    DEAL_CREATE = "deal.create"
    DEAL_UPDATE = "deal.update"
    DEAL_DELETE = "deal.delete"
    DEAL_ASSIGN = "deal.assign"
    DEAL_EXPORT = "deal.export"

    # Pipeline permissions
    PIPELINE_READ = "pipeline.read"
    PIPELINE_CREATE = "pipeline.create"
    PIPELINE_UPDATE = "pipeline.update"
    PIPELINE_DELETE = "pipeline.delete"

    # Activity permissions
    ACTIVITY_READ = "activity.read"
    ACTIVITY_CREATE = "activity.create"
    ACTIVITY_UPDATE = "activity.update"
    ACTIVITY_DELETE = "activity.delete"

    # Task permissions
    TASK_READ = "task.read"
    TASK_CREATE = "task.create"
    TASK_UPDATE = "task.update"
    TASK_DELETE = "task.delete"
    TASK_ASSIGN = "task.assign"

    # Email permissions
    EMAIL_READ = "email.read"
    EMAIL_CREATE = "email.create"
    EMAIL_SEND = "email.send"
    EMAIL_DELETE = "email.delete"
    EMAIL_TEMPLATE_MANAGE = "email.template_manage"

    # Campaign permissions
    CAMPAIGN_READ = "campaign.read"
    CAMPAIGN_CREATE = "campaign.create"
    CAMPAIGN_UPDATE = "campaign.update"
    CAMPAIGN_DELETE = "campaign.delete"
    CAMPAIGN_LAUNCH = "campaign.launch"

    # Workflow permissions
    WORKFLOW_READ = "workflow.read"
    WORKFLOW_CREATE = "workflow.create"
    WORKFLOW_UPDATE = "workflow.update"
    WORKFLOW_DELETE = "workflow.delete"
    WORKFLOW_EXECUTE = "workflow.execute"

    # Ticket permissions
    TICKET_READ = "ticket.read"
    TICKET_CREATE = "ticket.create"
    TICKET_UPDATE = "ticket.update"
    TICKET_DELETE = "ticket.delete"
    TICKET_ASSIGN = "ticket.assign"

    # Document permissions
    DOCUMENT_READ = "document.read"
    DOCUMENT_CREATE = "document.create"
    DOCUMENT_UPDATE = "document.update"
    DOCUMENT_DELETE = "document.delete"
    DOCUMENT_DOWNLOAD = "document.download"

    # Analytics permissions
    ANALYTICS_READ = "analytics.read"
    ANALYTICS_EXPORT = "analytics.export"
    REPORT_READ = "report.read"
    REPORT_CREATE = "report.create"
    REPORT_DELETE = "report.delete"
    FORECAST_READ = "forecast.read"
    FORECAST_CREATE = "forecast.create"

    # AI permissions
    AI_CHAT = "ai.chat"
    AI_INSIGHTS = "ai.insights"
    AI_QUERY = "ai.query"
    AI_EMAIL = "ai.email"

    # Search permissions
    SEARCH_GLOBAL = "search.global"

    # Notification permissions
    NOTIFICATION_READ = "notification.read"
    NOTIFICATION_MANAGE = "notification.manage"

    # Audit permissions
    AUDIT_READ = "audit.read"

    # User management permissions
    USER_READ = "user.read"
    USER_CREATE = "user.create"
    USER_UPDATE = "user.update"
    USER_DELETE = "user.delete"
    USER_INVITE = "user.invite"

    # Organization permissions
    ORG_READ = "org.read"
    ORG_UPDATE = "org.update"
    ORG_MANAGE = "org.manage"

    # Team permissions
    TEAM_READ = "team.read"
    TEAM_CREATE = "team.create"
    TEAM_UPDATE = "team.update"
    TEAM_DELETE = "team.delete"

    # API Key permissions
    API_KEY_READ = "api_key.read"
    API_KEY_CREATE = "api_key.create"
    API_KEY_DELETE = "api_key.delete"

    # Integration permissions
    INTEGRATION_READ = "integration.read"
    INTEGRATION_MANAGE = "integration.manage"

    # Settings permissions
    SETTINGS_READ = "settings.read"
    SETTINGS_UPDATE = "settings.update"
