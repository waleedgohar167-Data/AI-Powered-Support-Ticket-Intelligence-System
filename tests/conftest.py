"""Shared isolated test application and deterministic mocked provider fixture."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

from app.main import create_app
from app.schemas.ai import TicketAnalysis
from app.schemas.ticket import TicketCategory, TicketPriority, TicketSentiment


def default_analysis(_message: str, settings=None) -> TicketAnalysis:
    """Return a predictable schema-valid result without calling a paid API."""
    return TicketAnalysis(
        category=TicketCategory.GENERAL_INQUIRY,
        priority=TicketPriority.LOW,
        sentiment=TicketSentiment.NEUTRAL,
        intent="General support request",
        response_draft=(
            "Thank you for contacting support. Could you share a little more detail "
            "about what you need help with?"
        ),
        needs_human_review=False,
        review_reason="",
        prompt_injection_detected=False,
    )


@pytest.fixture()
def test_engine():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    yield engine
    engine.dispose()


@pytest.fixture()
def client(test_engine, monkeypatch):
    # Route tests use a deterministic provider stub. Real API calls are covered
    # by the candidate's manual Anthropic smoke test, not by the unit suite.
    monkeypatch.setattr("app.api.routes.tickets.analyze_with_anthropic", default_analysis)
    application = create_app(engine=test_engine)
    with TestClient(application) as test_client:
        yield test_client
