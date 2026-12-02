"""Ticket persistence operations; AI enrichment is added in Block 03."""

from sqlalchemy import Select, func, select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.models import Ticket
from app.schemas.ticket import TicketCategory, TicketCreate, TicketPriority


class StorageUnavailableError(RuntimeError):
    """Raised when a database operation cannot be completed safely."""


def create_ticket(db: Session, payload: TicketCreate) -> Ticket:
    ticket = Ticket(message=payload.message, analysis_status="pending")
    try:
        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        return ticket
    except SQLAlchemyError as exc:
        db.rollback()
        raise StorageUnavailableError("Ticket could not be stored.") from exc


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
            db.scalars(statement.order_by(Ticket.created_at.desc(), Ticket.id.desc()).offset(skip).limit(limit))
        )
        return records, total
    except SQLAlchemyError as exc:
        raise StorageUnavailableError("Tickets could not be retrieved.") from exc


def get_ticket(db: Session, ticket_id: int) -> Ticket | None:
    try:
        return db.get(Ticket, ticket_id)
    except SQLAlchemyError as exc:
        raise StorageUnavailableError("Ticket could not be retrieved.") from exc
