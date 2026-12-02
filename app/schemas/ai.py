"""Validated structured output contract for AI ticket analysis."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints, model_validator

from app.schemas.ticket import TicketCategory, TicketPriority, TicketSentiment

IntentLabel = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=120)]
ResponseDraft = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
ReviewReason = Annotated[str, StringConstraints(strip_whitespace=True, max_length=400)]


class TicketAnalysis(BaseModel):
    """Exact application-level contract required from the AI provider."""

    model_config = ConfigDict(extra="forbid")

    category: TicketCategory
    priority: TicketPriority
    sentiment: TicketSentiment
    intent: IntentLabel
    response_draft: ResponseDraft
    needs_human_review: bool
    review_reason: ReviewReason
    prompt_injection_detected: bool

    @model_validator(mode="after")
    def validate_review_reason(self) -> "TicketAnalysis":
        if self.needs_human_review and not self.review_reason:
            raise ValueError("review_reason is required when human review is requested")
        if not self.needs_human_review and self.review_reason:
            raise ValueError("review_reason must be empty when human review is not requested")
        return self
