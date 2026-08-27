"""Account/Company SQLAlchemy models."""
import uuid
from datetime import datetime
from sqlalchemy import String, Boolean, Text, Integer, Float, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base, CRMBaseModel


class Account(Base, CRMBaseModel):
    __tablename__ = "accounts"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    domain: Mapped[str | None] = mapped_column(String(200), nullable=True)
    website: Mapped[str | None] = mapped_column(String(300), nullable=True)
    industry: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    size: Mapped[str | None] = mapped_column(String(50), nullable=True)
    type: Mapped[str | None] = mapped_column(String(50), nullable=True)  # prospect, customer, partner, vendor
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    logo_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    # Location
    city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    state: Mapped[str | None] = mapped_column(String(100), nullable=True)
    country: Mapped[str | None] = mapped_column(String(100), nullable=True)
    address: Mapped[str | None] = mapped_column(Text, nullable=True)
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    # Financial
    annual_revenue: Mapped[float | None] = mapped_column(Float, nullable=True)
    employee_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    currency: Mapped[str] = mapped_column(String(10), default="INR")
    # Ownership
    owner_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), nullable=True, index=True)
    team_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), nullable=True)
    parent_account_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), nullable=True)
    # Health
    health_score: Mapped[int] = mapped_column(Integer, default=50)
    health_level: Mapped[str] = mapped_column(String(20), default="good")
    health_factors: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    # Additional
    tags: Mapped[list | None] = mapped_column(JSONB, nullable=True, default=list)
    custom_fields: Mapped[dict | None] = mapped_column(JSONB, nullable=True, default=dict)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    # Tracking
    last_activity_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    total_deal_value: Mapped[float] = mapped_column(Float, default=0.0)
    won_deal_value: Mapped[float] = mapped_column(Float, default=0.0)
    open_deal_count: Mapped[int] = mapped_column(Integer, default=0)
    won_deal_count: Mapped[int] = mapped_column(Integer, default=0)
    open_ticket_count: Mapped[int] = mapped_column(Integer, default=0)

    def __repr__(self):
        return f"<Account {self.name}>"
