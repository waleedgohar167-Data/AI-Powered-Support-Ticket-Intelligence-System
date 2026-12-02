# AI-Powered Support Ticket Intelligence System

**Project 01 | Block 02: Backend & Database Engineering**

A support-ticket intelligence application that accepts customer messages, classifies category, priority, sentiment and intent, drafts a professional response, and flags cases that need human review. The current Block 02 milestone implements validated ticket intake, persistent storage, retrieval endpoints, and database health monitoring. AI analysis is integrated in Block 03.

## Implemented in Block 02

- **Backend/API:** Python 3.11+ and FastAPI
- **Validation:** Pydantic v2 request and response models
- **Persistence:** SQLite with SQLAlchemy 2.x
- **Endpoints:** `POST /tickets/analyze`, `GET /tickets`, `GET /tickets/{id}`, `GET /health`
- **Error handling:** request validation, not-found handling, safe database-unavailable responses
- **Tests:** pytest and FastAPI TestClient, including persistence across app restart

`POST /tickets/analyze` currently accepts and stores the ticket with `analysis_status: "pending"`. Classification and response fields remain `null` until Block 03 adds the AI pipeline. This is intentional and avoids representing unperformed AI analysis as a completed result.

## Project structure

```text
AI-Powered-Support-Ticket-Intelligence-System/
├── app/
│   ├── api/routes/          # Ticket and health endpoints
│   ├── core/                # Environment-based settings
│   ├── db/                  # SQLAlchemy engine, session and ORM model
│   ├── schemas/             # Pydantic request/response contracts
│   ├── services/            # Ticket persistence workflow
│   ├── static/              # Dashboard assets (Block 04)
│   └── main.py              # FastAPI app factory and entry point
├── docs/                    # Architecture, schema, API and milestone evidence
├── tests/                   # Automated API and persistence tests
├── .env.example             # Configuration template; no real secrets
├── .gitignore
└── requirements.txt
```

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

If `.env` already exists, do not overwrite your local settings. The default database is `support_tickets.db` in the project root and is created automatically.

## Run the automated tests

```powershell
python -m pytest -v
```

Block 02 verification result: **15 tests passed** in the development environment. See `docs/BLOCK_02_EVIDENCE.md` for coverage and sample requests.

## Run the API

```powershell
uvicorn app.main:app --reload
```

- Interactive API docs: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`
- Ticket collection: `http://127.0.0.1:8000/tickets`

### PowerShell API smoke test

```powershell
$body = @{ message = "I need help accessing my account." } | ConvertTo-Json
$created = Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/tickets/analyze" -ContentType "application/json" -Body $body
$created | ConvertTo-Json -Depth 5
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8000/tickets" | ConvertTo-Json -Depth 5
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8000/tickets/$($created.id)" | ConvertTo-Json -Depth 5
Invoke-RestMethod -Method Get -Uri "http://127.0.0.1:8000/health" | ConvertTo-Json
```

## Configuration and secrets

The app reads `APP_NAME`, `APP_ENV`, and `DATABASE_URL` from the environment or local `.env`. Keep real API keys only in the local `.env` file. Never commit `.env` or paste secrets into source code, screenshots, logs, or GitHub. AI provider configuration is used in Block 03.

## Milestone delivery

| Block | Deadline | Outcome |
|---|---:|---|
| 01 | 12:30 PM | Architecture, stack rationale, database schema, API contract, repository skeleton |
| 02 | 2:00 PM | FastAPI backend, Pydantic validation, SQLite persistence, endpoint evidence |
| 03 | 3:15 PM | AI classification, response generation, safeguards, five test cases |
| 04 | 4:15 PM | Integrated ticket dashboard |
| 05 | 5:00 PM | 15+ scenario test report and fixes |
| 06 | 5:30 PM | Clean codebase and complete technical documentation |
| 07 | 6:00 PM | Final demo and project submission |

See `docs/TECHNICAL_BLUEPRINT.md`, `docs/API_SPECIFICATION.md`, and `docs/BLOCK_02_EVIDENCE.md` for technical details.
