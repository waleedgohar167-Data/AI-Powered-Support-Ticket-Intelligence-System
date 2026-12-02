"""Pydantic request and response contracts for tickets."""

from datetime import datetime, timezone
from enum import Enum
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, StringConstraints, field_validator


class TicketCategory(str, Enum):
    BILLING = "Billing"
    TECHNICAL_SUPPORT = "Technical Support"
    ACCOUNT = "Account"
    GENERAL_INQUIRY = "General Inquiry"
    OTHER = "Other"


class TicketPriority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class TicketSentiment(str, Enum):
    POSITIVE = "Positive"
    NEUTRAL = "Neutral"
    NEGATIVE = "Negative"
    MIXED = "Mixed"


class AnalysisStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


TicketMessage = Annotated[
    str,
    StringConstraints(strict=True, strip_whitespace=True, min_length=1, max_length=10000),
]


class TicketCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: TicketMessage


class TicketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ticket_ref: UUID
    message: str
    analysis_status: AnalysisStatus
    category: TicketCategory | None = None
    priority: TicketPriority | None = None
    sentiment: TicketSentiment | None = None
    intent: str | None = None
    response_draft: str | None = None
    needs_human_review: bool | None = None
    review_reason: str | None = None
    prompt_injection_detected: bool = False
    ai_provider: str | None = None
    ai_model: str | None = None
    created_at: datetime

    @field_validator("created_at")
    @classmethod
    def normalize_created_at(cls, value: datetime) -> datetime:
        """SQLite may return a naive datetime; expose it explicitly as UTC."""
        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc)


class TicketListResponse(BaseModel):
    items: list[TicketResponse]
    total: int
    skip: int
    limit: int


class HealthResponse(BaseModel):
    status: str
    database: str
