"""Frontend delivery and same-origin integration checks for Block 04."""


def test_dashboard_route_returns_application_shell(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Ticket intelligence" in response.text
    assert "ticketTableBody" in response.text
    assert "/static/dashboard.css" in response.text
    assert "/static/dashboard.js" in response.text


def test_dashboard_stylesheet_is_served(client):
    response = client.get("/static/dashboard.css")
    assert response.status_code == 200
    assert "text/css" in response.headers["content-type"]
    assert ".metrics-grid" in response.text
    assert "@media" in response.text


def test_dashboard_script_uses_real_api_and_safe_text_rendering(client):
    response = client.get("/static/dashboard.js")
    assert response.status_code == 200
    assert "javascript" in response.headers["content-type"]
    assert 'fetchJson("/tickets?skip=0&limit=100")' in response.text
    assert 'fetchJson("/health")' in response.text
    assert 'fetchJson("/tickets/analyze"' in response.text
    assert "textContent" in response.text


def test_dashboard_reflects_created_ticket_from_live_api(client):
    created = client.post("/tickets/analyze", json={"message": "My account is locked."})
    assert created.status_code == 201

    dashboard = client.get("/")
    tickets = client.get("/tickets?skip=0&limit=100")

    assert dashboard.status_code == 200
    assert tickets.status_code == 200
    assert tickets.json()["total"] == 1
    assert tickets.json()["items"][0]["id"] == created.json()["id"]
