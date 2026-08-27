"""Application configuration using Pydantic Settings."""
from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import field_validator


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Application
    APP_NAME: str = "NexaCRM"
    APP_VERSION: str = "1.0.0"
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    DEBUG: bool = True
    ENVIRONMENT: str = "development"
    API_V1_STR: str = "/api/v1"
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    ALLOWED_HOSTS: List[str] = ["*"]

    # Database
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_USER: str = "nexacrm"
    DATABASE_PASSWORD: str = "nexacrm"
    DATABASE_NAME: str = "nexacrm"
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 10
    DATABASE_POOL_TIMEOUT: int = 30
    DATABASE_ECHO: bool = False

    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.DATABASE_USER}:{self.DATABASE_PASSWORD}@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}"

    @property
    def DATABASE_URL_SYNC(self) -> str:
        return f"postgresql://{self.DATABASE_USER}:{self.DATABASE_PASSWORD}@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}"

    # Redis
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: Optional[str] = None

    @property
    def REDIS_URL(self) -> str:
        auth = f":{self.REDIS_PASSWORD}@" if self.REDIS_PASSWORD else ""
        return f"redis://{auth}{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"

    # JWT Authentication
    SECRET_KEY: str = "nexacrm-secret-key-change-in-production-immediately"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Password Hashing
    PASSWORD_MIN_LENGTH: int = 8

    # MinIO / S3
    MINIO_ENDPOINT: str = "localhost:9000"
    MINIO_ACCESS_KEY: str = "minioadmin"
    MINIO_SECRET_KEY: str = "minioadmin"
    MINIO_BUCKET: str = "nexacrm"
    MINIO_SECURE: bool = False

    # SMTP Email
    SMTP_HOST: str = "localhost"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_FROM_EMAIL: str = "noreply@nexacrm.io"
    SMTP_FROM_NAME: str = "NexaCRM"
    SMTP_USE_TLS: bool = True

    # AI / LLM
    LLM_PROVIDER: str = "mock"
    LLM_MODEL: str = "gpt-4o"
    LLM_API_KEY: str = ""
    LLM_BASE_URL: str = ""
    LLM_MAX_TOKENS: int = 4096
    LLM_TEMPERATURE: float = 0.1
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    EMBEDDING_DIMENSIONS: int = 1536

    # RAG
    RAG_CHUNK_SIZE: int = 512
    RAG_CHUNK_OVERLAP: int = 64
    RAG_TOP_K: int = 10
    RAG_RERANK_TOP_N: int = 5
    RAG_SIMILARITY_THRESHOLD: float = 0.7

    # Observability
    OTEL_EXPORTER_ENDPOINT: str = "http://localhost:4317"
    LANGFUSE_PUBLIC_KEY: str = ""
    LANGFUSE_SECRET_KEY: str = ""
    LANGFUSE_HOST: str = "http://localhost:3001"
    PROMETHEUS_ENABLED: bool = True

    # Rate Limiting
    RATE_LIMIT_LOGIN: int = 10
    RATE_LIMIT_API: int = 100
    RATE_LIMIT_AI: int = 20
    RATE_LIMIT_EXPORT: int = 5
    RATE_LIMIT_WINDOW_SECONDS: int = 60

    # Feature Flags
    FEATURE_AI_ENABLED: bool = True
    FEATURE_WORKFLOWS_ENABLED: bool = True
    FEATURE_INTEGRATIONS_ENABLED: bool = True
    FEATURE_BETA_FEATURES: bool = False

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}


settings = Settings()

# Feature branch update: feat/lead-qualification-scoring

# Feature branch update: feat/pipeline-kanban-deals

# Feature branch update: feat/ai-copilot-agents

# Feature branch update: feat/workflow-automation-dag

# Feature branch update: feat/customer-360-analytics

# Feature branch update: feat/lead-qualification-scoring

# Feature branch update: feat/pipeline-kanban-deals

# Feature branch update: feat/ai-copilot-agents

# Feature branch update: feat/workflow-automation-dag

# Feature branch update: feat/customer-360-analytics

# Feature: feat/lead-scoring

# Feature: feat/deals-kanban

# Feature: feat/ai-copilot

# Feature: feat/workflow-engine

# Feature: feat/customer-360
