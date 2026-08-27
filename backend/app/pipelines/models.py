"""Pipeline SQLAlchemy models."""
import uuid
from sqlalchemy import String, Boolean, Text, Integer, Float
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base, CRMBaseModel


class Pipeline(Base, CRMBaseModel):
    __tablename__ = "pipelines"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_default: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    settings: Mapped[dict | None] = mapped_column(JSONB, nullable=True, default=dict)

    def __repr__(self):
        return f"<Pipeline {self.name}>"


class PipelineStage(Base, CRMBaseModel):
    __tablename__ = "pipeline_stages"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    pipeline_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    key: Mapped[str] = mapped_column(String(50), nullable=False)
    order: Mapped[int] = mapped_column(Integer, nullable=False)
    probability: Mapped[int] = mapped_column(Integer, default=0)
    expected_duration_days: Mapped[int | None] = mapped_column(Integer, nullable=True)
    required_fields: Mapped[list | None] = mapped_column(JSONB, nullable=True, default=list)
    validation_rules: Mapped[dict | None] = mapped_column(JSONB, nullable=True, default=dict)
    automation_triggers: Mapped[list | None] = mapped_column(JSONB, nullable=True, default=list)
    color: Mapped[str | None] = mapped_column(String(20), nullable=True)
    is_won: Mapped[bool] = mapped_column(Boolean, default=False)
    is_lost: Mapped[bool] = mapped_column(Boolean, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
