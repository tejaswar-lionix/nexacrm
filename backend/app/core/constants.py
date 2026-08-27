"""Application-wide constants and enumerations."""
from enum import Enum


class LeadStatus(str, Enum):
    NEW = "new"
    CONTACTED = "contacted"
    QUALIFIED = "qualified"
    UNQUALIFIED = "unqualified"
    NURTURING = "nurturing"
    CONVERTED = "converted"
    LOST = "lost"


class LeadSource(str, Enum):
    WEBSITE = "website"
    REFERRAL = "referral"
    LINKEDIN = "linkedin"
    EMAIL = "email"
    CAMPAIGN = "campaign"
    COLD_OUTREACH = "cold_outreach"
    EVENT = "event"
    ADVERTISEMENT = "advertisement"
    PARTNER = "partner"
    MANUAL = "manual"
    API = "api"


class LeadPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class DealStage(str, Enum):
    NEW_LEAD = "new_lead"
    QUALIFIED = "qualified"
    DISCOVERY = "discovery"
    PROPOSAL = "proposal"
    NEGOTIATION = "negotiation"
    CLOSED_WON = "closed_won"
    CLOSED_LOST = "closed_lost"


class DealRisk(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TaskPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


class TicketStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    WAITING_CUSTOMER = "waiting_customer"
    RESOLVED = "resolved"
    CLOSED = "closed"


class TicketPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ActivityType(str, Enum):
    CALL = "call"
    MEETING = "meeting"
    EMAIL = "email"
    TASK = "task"
    NOTE = "note"
    REMINDER = "reminder"
    FOLLOW_UP = "follow_up"


class CampaignType(str, Enum):
    EMAIL = "email"
    LEAD_GENERATION = "lead_generation"
    OUTREACH = "outreach"
    EVENT = "event"
    WEBINAR = "webinar"
    REFERRAL = "referral"


class CampaignStatus(str, Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class WorkflowNodeType(str, Enum):
    TRIGGER = "trigger"
    CONDITION = "condition"
    ACTION = "action"
    DELAY = "delay"
    AI_ACTION = "ai_action"
    END = "end"


class WorkflowActionType(str, Enum):
    SEND_EMAIL = "send_email"
    CREATE_TASK = "create_task"
    UPDATE_LEAD = "update_lead"
    ASSIGN_OWNER = "assign_owner"
    ADD_TAG = "add_tag"
    CREATE_DEAL = "create_deal"
    NOTIFY_USER = "notify_user"
    CALL_AI = "call_ai"
    WEBHOOK = "webhook"


class WorkflowRunStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    PAUSED = "paused"


class EmailStatus(str, Enum):
    DRAFT = "draft"
    QUEUED = "queued"
    SENT = "sent"
    DELIVERED = "delivered"
    OPENED = "opened"
    CLICKED = "clicked"
    BOUNCED = "bounced"
    FAILED = "failed"


class DocumentType(str, Enum):
    PDF = "pdf"
    DOCX = "docx"
    TXT = "txt"
    MARKDOWN = "markdown"
    CSV = "csv"
    XLSX = "xlsx"
    IMAGE = "image"
    OTHER = "other"


class NotificationType(str, Enum):
    TASK = "task"
    DEAL = "deal"
    LEAD = "lead"
    MENTION = "mention"
    WORKFLOW = "workflow"
    SYSTEM = "system"
    AI_RECOMMENDATION = "ai_recommendation"
    ASSIGNMENT = "assignment"
    REMINDER = "reminder"


class AuditAction(str, Enum):
    LOGIN = "login"
    LOGOUT = "logout"
    CREATE = "create"
    READ = "read"
    UPDATE = "update"
    DELETE = "delete"
    EXPORT = "export"
    IMPORT_ = "import"
    EMAIL_SENT = "email_sent"
    AI_TOOL_CALL = "ai_tool_call"
    AI_SQL_EXEC = "ai_sql_exec"
    PERMISSION_CHANGE = "permission_change"
    API_KEY_CHANGE = "api_key_change"
    DOCUMENT_ACCESS = "document_access"
    BULK_ACTION = "bulk_action"


class AgentType(str, Enum):
    CRM_ASSISTANT = "crm_assistant"
    SALES = "sales"
    EMAIL = "email"
    ANALYTICS = "analytics"
    KNOWLEDGE = "knowledge"
    CUSTOMER_INTELLIGENCE = "customer_intelligence"
    WORKFLOW = "workflow"
    DATA_QUALITY = "data_quality"
    FORECAST = "forecast"
    RESEARCH = "research"


class ForecastType(str, Enum):
    BEST_CASE = "best_case"
    COMMIT = "commit"
    MOST_LIKELY = "most_likely"
    WORST_CASE = "worst_case"


class CustomerHealthLevel(str, Enum):
    EXCELLENT = "excellent"
    GOOD = "good"
    AT_RISK = "at_risk"
    CRITICAL = "critical"


class Currency(str, Enum):
    INR = "INR"
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"


class UserRole(str, Enum):
    SUPER_ADMIN = "super_admin"
    ORG_ADMIN = "org_admin"
    SALES_MANAGER = "sales_manager"
    SALES_REP = "sales_rep"
    MARKETING_MANAGER = "marketing_manager"
    SUPPORT_AGENT = "support_agent"
    ANALYST = "analyst"
    VIEWER = "viewer"
