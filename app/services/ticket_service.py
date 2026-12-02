"""Ticket persistence and AI-analysis result operations."""

from sqlalchemy import Select, func, select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.models import Ticket
from app.schemas.ai import TicketAnalysis
from app.schemas.ticket import TicketCategory, TicketCreate, TicketPriority
from app.services.ai_service import SAFE_REVIEW_RESPONSE, detect_prompt_injection


class StorageUnavailableError(RuntimeError):
    """Raised when a database operation cannot be completed safely."""


def create_ticket(db: Session, payload: TicketCreate) -> Ticket:
    """Persist intake first so an AI provider outage never loses the ticket."""
    ticket = Ticket(message=payload.message, analysis_status="pending")
    try:
        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        return ticket
    except SQLAlchemyError as exc:
        db.rollback()
        raise StorageUnavailableError("Ticket could not be stored.") from exc


def save_ticket_analysis(
    db: Session,
    ticket: Ticket,
    analysis: TicketAnalysis,
    *,
    provider: str,
    model: str,
) -> Ticket:
    """Persist a validated structured AI analysis onto an existing ticket."""
    ticket.analysis_status = "completed"
    ticket.category = analysis.category.value
    ticket.priority = analysis.priority.value
    ticket.sentiment = analysis.sentiment.value
    ticket.intent = analysis.intent
    ticket.response_draft = analysis.response_draft
    ticket.needs_human_review = analysis.needs_human_review
    ticket.review_reason = analysis.review_reason or None
    ticket.prompt_injection_detected = analysis.prompt_injection_detected
    ticket.ai_provider = provider
    ticket.ai_model = model
    try:
        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        return ticket
    except SQLAlchemyError as exc:
        db.rollback()
        raise StorageUnavailableError("Ticket analysis could not be stored.") from exc


def mark_ticket_analysis_failed(
    db: Session,
    ticket: Ticket,
    *,
    provider: str,
    model: str,
) -> Ticket:
    """Retain the ticket and route it for manual review when AI is unavailable."""
    ticket.analysis_status = "failed"
    ticket.needs_human_review = True
    ticket.review_reason = "AI analysis could not be completed; manual review is required."
    ticket.response_draft = SAFE_REVIEW_RESPONSE
    ticket.prompt_injection_detected = detect_prompt_injection(ticket.message)
    ticket.ai_provider = provider
    ticket.ai_model = model
    try:
        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        return ticket
    except SQLAlchemyError as exc:
        db.rollback()
        raise StorageUnavailableError("Ticket fallback status could not be stored.") from exc


def list_tickets(
    db: Session,
    *,
    skip: int,
    limit: int,
    category: TicketCategory | None = None,
    priority: TicketPriority | None = None,
    needs_human_review: bool | None = None,
) -> tuple[list[Ticket], int]:
    try:
        statement: Select[tuple[Ticket]] = select(Ticket)
        count_statement = select(func.count()).select_from(Ticket)

        if category is not None:
            statement = statement.where(Ticket.category == category.value)
            count_statement = count_statement.where(Ticket.category == category.value)
        if priority is not None:
            statement = statement.where(Ticket.priority == priority.value)
            count_statement = count_statement.where(Ticket.priority == priority.value)
        if needs_human_review is not None:
            statement = statement.where(Ticket.needs_human_review.is_(needs_human_review))
            count_statement = count_statement.where(Ticket.needs_human_review.is_(needs_human_review))

        total = db.scalar(count_statement) or 0
        records = list(
            db.scalars(
                statement.order_by(Ticket.created_at.desc(), Ticket.id.desc())
                .offset(skip)
                .limit(limit)
            )
        )
        return records, total
    except SQLAlchemyError as exc:
        raise StorageUnavailableError("Tickets could not be retrieved.") from exc


def get_ticket(db: Session, ticket_id: int) -> Ticket | None:
    try:
        return db.get(Ticket, ticket_id)
    except SQLAlchemyError as exc:
        raise StorageUnavailableError("Ticket could not be retrieved.") from exc
