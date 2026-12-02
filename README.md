# AI-Powered Support Ticket Intelligence System

**Project 01 | Block 03: AI Integration & Intelligence Layer**

A support-ticket intelligence application that accepts customer messages through an API, classifies category/priority/sentiment/intent, drafts a professional customer response, stores the result, and flags cases that need human review.

## Implemented so far

### Block 01 — Technical planning
- Architecture diagram, technology rationale, database schema, API contract, repository structure.

### Block 02 — Backend and database
- Python 3.11+ and FastAPI.
- Pydantic v2 validation.
- SQLite with SQLAlchemy 2.x.
- Required ticket intake, list, detail and health endpoints.
- Database persistence, pagination, safe errors and restart-persistence coverage.

### Block 03 — AI intelligence layer
- Anthropic Python SDK and Messages API structured JSON output.
- Category: `Billing`, `Technical Support`, `Account`, `General Inquiry`, `Other`.
- Priority: `Low`, `Medium`, `High`, `Critical`.
- Sentiment: `Positive`, `Neutral`, `Negative`, `Mixed`.
- Short intent classification and professional response draft.
- Pydantic validation of model output.
- Prompt-injection and unsupported-commitment safeguards.
- Human-review escalation for critical, financial, account-security and suspicious cases.
- Safe failure behavior: tickets are retained if the provider is unavailable or output validation fails.
- Response-draft spacing normalization and sentiment consistency rules for clear adverse experiences.

The response is a draft only. The system does not automatically send customer messages, issue refunds, change accounts, or claim that an action was completed.

## Technology stack

| Layer | Technology |
|---|---|
| Backend | Python + FastAPI |
| Validation | Pydantic v2 |
| Database | SQLite + SQLAlchemy |
| AI | Anthropic Messages API |
| Testing | pytest + FastAPI TestClient |
| Frontend | HTML, CSS, JavaScript (Block 04) |

## Project structure

```text
AI-Powered-Support-Ticket-Intelligence-System/
├── app/
│   ├── api/routes/          # Ticket and health endpoints
│   ├── core/                # Environment-based settings
│   ├── db/                  # SQLAlchemy engine, models and migrations
│   ├── schemas/             # Request, response and AI output contracts
│   ├── services/            # Ticket persistence and Anthropic AI pipeline
│   ├── static/              # Dashboard assets (Block 04)
│   └── main.py              # FastAPI app factory and entry point
├── docs/                    # Technical and milestone evidence
├── scripts/                 # Candidate-side live verification scripts
├── tests/                   # API, persistence, AI and safety tests
├── .env.example             # Configuration template; no real secrets
├── .gitignore
└── requirements.txt
```

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

Add the authorized Anthropic API key and model to local `.env`:

```dotenv
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=your_authorized_anthropic_api_key
ANTHROPIC_MODEL=claude-sonnet-5-5
AI_TIMEOUT_SECONDS=35
AI_MAX_TOKENS=900
```

Do not overwrite an existing `.env`. Never commit `.env` or paste API keys into chat, source code, screenshots, logs, or GitHub. See `docs/ANTHROPIC_CONFIGURATION.md` for the full setup and safety notes.

## Run automated tests

```powershell
python -m pytest -v
```

Provider-mocked tests verify the structured pipeline and safeguards without consuming API credits. Once the local API key is configured and authorized, run `powershell -ExecutionPolicy Bypass -File .\scripts\run_block03_live_tests.ps1` for five real Anthropic-backed synthetic test cases. See `docs/BLOCK_03_EVIDENCE.md`.

## Run the API

```powershell
uvicorn app.main:app --reload
```

- Swagger UI: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`
- Tickets: `http://127.0.0.1:8000/tickets`

## API endpoint summary

| Method | Endpoint | Function |
|---|---|---|
| POST | `/tickets/analyze` | Store, analyze and return a ticket |
| GET | `/tickets` | List tickets with pagination and filters |
| GET | `/tickets/{id}` | Retrieve one ticket |
| GET | `/health` | Check API and database health |

If Anthropic is unavailable or the structured output fails validation, the ticket is still saved and returned with `analysis_status=failed` and human review required. This avoids losing customer tickets and does not invent an AI result.

## Evidence and documentation

- `docs/TECHNICAL_BLUEPRINT.md`
- `docs/API_SPECIFICATION.md`
- `docs/database_schema.sql`
- `docs/BLOCK_02_EVIDENCE.md`
- `docs/BLOCK_03_EVIDENCE.md`
- `docs/STRUCTURED_OUTPUT_EXAMPLES.md`
- `docs/ANTHROPIC_CONFIGURATION.md`

## Remaining milestones

| Block | Outcome |
|---|---|
| 04 | Functional dashboard connected to live backend APIs |
| 05 | 15+ scenario QA report and API/database failure tests |
| 06 | Final code cleanup, README, setup and limitations |
| 07 | Complete application demonstration and final submission |
