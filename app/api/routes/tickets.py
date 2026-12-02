"""Ticket intake and retrieval endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.ticket import (
    TicketCategory,
    TicketCreate,
    TicketListResponse,
    TicketPriority,
    TicketResponse,
)
from app.services.ticket_service import (
    StorageUnavailableError,
    create_ticket,
    get_ticket,
    list_tickets,
)

router = APIRouter(prefix="/tickets", tags=["tickets"])
DbSession = Annotated[Session, Depends(get_db)]


@router.post(
    "/analyze",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Accept and store a support ticket",
)
def analyze_ticket(payload: TicketCreate, db: DbSession) -> TicketResponse:
    """Store a validated ticket as pending; AI enrichment arrives in Block 03."""
    try:
        return create_ticket(db, payload)
    except StorageUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Ticket storage is temporarily unavailable. Please try again.",
        ) from exc


@router.get("", response_model=TicketListResponse, summary="List stored tickets")
def read_tickets(
    db: DbSession,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    category: TicketCategory | None = None,
    priority: TicketPriority | None = None,
    needs_human_review: bool | None = None,
) -> TicketListResponse:
    try:
        items, total = list_tickets(
            db,
            skip=skip,
            limit=limit,
            category=category,
            priority=priority,
            needs_human_review=needs_human_review,
        )
        return TicketListResponse(items=items, total=total, skip=skip, limit=limit)
    except StorageUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Ticket storage is temporarily unavailable. Please try again.",
        ) from exc


@router.get("/{ticket_id}", response_model=TicketResponse, summary="Get a ticket by ID")
def read_ticket(ticket_id: int, db: DbSession) -> TicketResponse:
    if ticket_id < 1:
        raise HTTPException(status_code=422, detail="Ticket ID must be a positive integer.")
    try:
        ticket = get_ticket(db, ticket_id)
    except StorageUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Ticket storage is temporarily unavailable. Please try again.",
        ) from exc

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found.")
    return ticket
