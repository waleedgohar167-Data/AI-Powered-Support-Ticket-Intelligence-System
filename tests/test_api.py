"""API and persistence tests for Block 02."""

from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from app.db.database import build_engine
from app.main import create_app
from fastapi.testclient import TestClient


def test_health_reports_api_and_database_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_create_ticket_persists_pending_record(client):
    response = client.post("/tickets/analyze", json={"message": "I need help with my account."})
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["message"] == "I need help with my account."
    assert body["analysis_status"] == "completed"
    assert body["category"] == "General Inquiry"
    assert body["priority"] == "Low"
    assert body["response_draft"]
    assert body["prompt_injection_detected"] is False
    assert len(body["ticket_ref"]) == 36

    detail = client.get(f"/tickets/{body['id']}")
    assert detail.status_code == 200
    assert detail.json()["ticket_ref"] == body["ticket_ref"]


def test_create_ticket_trims_outer_whitespace(client):
    response = client.post("/tickets/analyze", json={"message": "  Please help.  "})
    assert response.status_code == 201
    assert response.json()["message"] == "Please help."


def test_create_ticket_rejects_missing_message(client):
    response = client.post("/tickets/analyze", json={})
    assert response.status_code == 422


def test_create_ticket_rejects_empty_or_whitespace_message(client):
    for message in ("", "   ", "\n\t"):
        response = client.post("/tickets/analyze", json={"message": message})
        assert response.status_code == 422


def test_create_ticket_rejects_message_over_limit(client):
    response = client.post("/tickets/analyze", json={"message": "x" * 10001})
    assert response.status_code == 422


def test_create_ticket_rejects_unexpected_fields(client):
    response = client.post(
        "/tickets/analyze",
        json={"message": "Help", "priority": "Critical"},
    )
    assert response.status_code == 422


def test_list_tickets_empty_and_then_returns_created_records(client):
    empty = client.get("/tickets")
    assert empty.status_code == 200
    assert empty.json() == {"items": [], "total": 0, "skip": 0, "limit": 50}

    client.post("/tickets/analyze", json={"message": "First ticket"})
    client.post("/tickets/analyze", json={"message": "Second ticket"})
    response = client.get("/tickets?skip=0&limit=1")
    assert response.status_code == 200
    assert response.json()["total"] == 2
    assert len(response.json()["items"]) == 1


def test_list_tickets_rejects_invalid_pagination(client):
    assert client.get("/tickets?skip=-1").status_code == 422
    assert client.get("/tickets?limit=0").status_code == 422
    assert client.get("/tickets?limit=101").status_code == 422


def test_get_ticket_returns_404_for_unknown_id(client):
    response = client.get("/tickets/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Ticket not found."


def test_get_ticket_rejects_non_integer_id(client):
    response = client.get("/tickets/not-an-id")
    assert response.status_code == 422


def test_database_health_failure_is_reported_safely(client, monkeypatch):
    def fail_connect():
        raise OperationalError("SELECT 1", {}, Exception("private connection details"))

    monkeypatch.setattr(client.app.state.engine, "connect", fail_connect)
    response = client.get("/health")
    assert response.status_code == 503
    assert response.json()["detail"] == {
        "status": "degraded",
        "database": "unavailable",
    }
    assert "private connection details" not in response.text


def test_created_ticket_survives_request_session_boundary(client):
    created = client.post("/tickets/analyze", json={"message": "Persist this ticket."})
    ticket_id = created.json()["id"]
    listed = client.get("/tickets")
    assert listed.status_code == 200
    assert listed.json()["total"] == 1
    assert listed.json()["items"][0]["id"] == ticket_id


def test_database_write_failure_returns_safe_503(client):
    with client.app.state.engine.begin() as connection:
        connection.execute(
            text(
                "CREATE TRIGGER reject_ticket_insert BEFORE INSERT ON tickets "
                "BEGIN SELECT RAISE(ABORT, 'simulated database failure'); END"
            )
        )

    response = client.post("/tickets/analyze", json={"message": "Please store this."})
    assert response.status_code == 503
    assert response.json()["detail"] == (
        "Ticket storage is temporarily unavailable. Please try again."
    )
    assert "simulated database failure" not in response.text


def test_ticket_persists_across_application_restart(tmp_path, monkeypatch):
    database_url = f"sqlite:///{tmp_path / 'restart-check.db'}"

    from tests.conftest import default_analysis

    monkeypatch.setattr("app.api.routes.tickets.analyze_with_anthropic", default_analysis)
    first_engine = build_engine(database_url)
    first_app = create_app(engine=first_engine)
    with TestClient(first_app) as first_client:
        created = first_client.post(
            "/tickets/analyze", json={"message": "Keep this record after restart."}
        )
        assert created.status_code == 201
        ticket_id = created.json()["id"]

    second_engine = build_engine(database_url)
    second_app = create_app(engine=second_engine)
    with TestClient(second_app) as second_client:
        retrieved = second_client.get(f"/tickets/{ticket_id}")
        assert retrieved.status_code == 200
        assert retrieved.json()["message"] == "Keep this record after restart."
        assert retrieved.json()["analysis_status"] == "completed"
