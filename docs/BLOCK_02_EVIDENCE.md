# Block 02 — Backend & Database Engineering Evidence

**Milestone:** Block 02 — Backend & Database Engineering  
**Target submission:** 2:00 PM  
**Implementation status:** Complete in local development workspace; candidate should rerun the commands below in their Windows environment and commit the verified result.

## Implemented capabilities

| Requirement | Implementation | Verification |
|---|---|---|
| FastAPI backend | `app/main.py` application factory | TestClient starts the app |
| Pydantic validation | `app/schemas/ticket.py` | Empty, whitespace, oversized, missing and extra-field inputs return 422 |
| Database connectivity | SQLAlchemy engine and request-scoped sessions | `/health` checks the database with `SELECT 1` |
| Persistent storage | SQLite `tickets` table and SQLAlchemy model | Create, list, retrieve and restart-persistence tests |
| Required POST endpoint | `POST /tickets/analyze` | Returns 201 with saved pending ticket |
| Required list endpoint | `GET /tickets` | Supports pagination and filters |
| Required detail endpoint | `GET /tickets/{id}` | Returns 404 when record is absent |
| Required health endpoint | `GET /health` | Returns 200 when database is available, 503 when not |
| Error handling | Safe storage-unavailable responses | Simulated database write and health failures |

## Deliberate Block 02 boundary

The POST path matches the assignment's required endpoint name, but Block 02 only accepts, validates and persists the incoming ticket. It returns `analysis_status: "pending"` and null AI-derived fields. The classification, priority, sentiment, intent, response draft, and human-review decision are intentionally deferred to Block 03. The API does not claim an AI analysis happened when it has not.

## Automated test evidence

Command:

```powershell
python -m pytest -q
```

Development workspace result:

```text
...............                                                          [100%]
15 passed
```

Coverage includes:

1. Healthy API/database response.
2. Ticket creation and persisted retrieval.
3. Whitespace trimming.
4. Missing, empty and whitespace-only message rejection.
5. Message length boundary enforcement.
6. Rejection of unexpected request fields.
7. Empty and populated ticket listing.
8. Pagination boundary validation.
9. Unknown ticket returns 404.
10. Invalid ticket ID returns 422.
11. Database health failure returns a safe 503 response.
12. Database write failure returns a safe 503 response.
13. Ticket remains retrievable after recreating the app against the same SQLite file.

## Candidate-side runtime evidence to capture

Run the API in PowerShell:

```powershell
uvicorn app.main:app --reload
```

In a second PowerShell window:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health

$body = @{ message = "I need help accessing my account." } | ConvertTo-Json
$created = Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/tickets/analyze" -ContentType "application/json" -Body $body
$created | ConvertTo-Json -Depth 5

Invoke-RestMethod http://127.0.0.1:8000/tickets | ConvertTo-Json -Depth 5
Invoke-RestMethod "http://127.0.0.1:8000/tickets/$($created.id)" | ConvertTo-Json -Depth 5
```

Capture terminal evidence showing the health response, `201` ticket creation (including `analysis_status: pending`), list response, and detail response. Also open `http://127.0.0.1:8000/docs` to show the generated API contract.

## Known limitations for this milestone

- AI classification and response generation are not implemented until Block 03.
- The dashboard is not implemented until Block 04.
- Authentication, authorization, deployment, and production database operations are outside this local six-hour milestone's current scope.
- SQLite is selected for local delivery; PostgreSQL can be introduced later if required.
