# AI-Powered Support Ticket Intelligence System

**Project 01 | Blocks 01–04: Planning, Backend, AI Intelligence & Dashboard**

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

### Block 04 — Frontend and system integration
- Responsive operations dashboard served directly by FastAPI.
- Live API-backed statistics, category distribution and priority overview.
- Search and category, priority and human-review filters for recent tickets.
- Ticket inspector with customer message, sentiment, AI intent, review reason, response draft and provider metadata.
- Ticket creation through the actual AI-backed intake endpoint; response drafts can be copied but are never sent automatically.

## Technology stack

| Layer | Technology |
|---|---|
| Backend | Python + FastAPI |
| Validation | Pydantic v2 |
| Database | SQLite + SQLAlchemy |
| AI | Anthropic Messages API |
| Testing | pytest + FastAPI TestClient |
| Frontend | HTML, CSS, JavaScript served by FastAPI |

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

## Block 04 — Live dashboard

Block 04 adds a responsive same-origin dashboard served by FastAPI. It reads live records from `GET /tickets?skip=0&limit=100`, checks service health through `GET /health`, and submits new customer messages through `POST /tickets/analyze`. The dashboard shows total tickets, completed analyses, high/critical tickets, human-review count, category distribution, priority distribution, searchable/filterable tickets, and a ticket inspector with the customer message, AI intent, review reason, sentiment, provider/model, and response draft.

The dashboard uses vanilla HTML, CSS and JavaScript; it requires no separate frontend build process, Node.js installation, CORS configuration, or external CDN. API-provided strings are inserted through DOM `textContent` rather than HTML interpolation. Creating a ticket sends a live analysis request to the configured AI provider and may consume API credits.

### Run the API and dashboard

```powershell
uvicorn app.main:app --reload
```

- Dashboard: `http://127.0.0.1:8000/`
- Swagger UI: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`
- Tickets: `http://127.0.0.1:8000/tickets`

If port 8000 is already occupied, start the application with `python -m uvicorn app.main:app --host 127.0.0.1 --port 8001` and open `http://127.0.0.1:8001/`.

## API endpoint summary

| Method | Endpoint | Function |
|---|---|---|
| POST | `/tickets/analyze` | Store, analyze and return a ticket |
| GET | `/tickets` | List tickets with pagination and filters |
| GET | `/tickets/{id}` | Retrieve one ticket |
| GET | `/health` | Check API and database health |
| GET | `/` | Serve the live dashboard |
| GET | `/static/{asset}` | Serve dashboard CSS and JavaScript |

If Anthropic is unavailable or the structured output fails validation, the ticket is still saved and returned with `analysis_status=failed` and human review required. This avoids losing customer tickets and does not invent an AI result.

## Evidence and documentation

- `docs/TECHNICAL_BLUEPRINT.md`
- `docs/API_SPECIFICATION.md`
- `docs/database_schema.sql`
- `docs/BLOCK_02_EVIDENCE.md`
- `docs/BLOCK_03_EVIDENCE.md`
- `docs/STRUCTURED_OUTPUT_EXAMPLES.md`
- `docs/BLOCK_04_EVIDENCE.md`
- `docs/ANTHROPIC_CONFIGURATION.md`

## Remaining milestones

| Block | Outcome |
|---|---|
| 04 | Responsive live dashboard (implemented; candidate browser screenshot/recording to be captured) |
| 05 | 15+ scenario QA report and API/database failure tests |
| 06 | Final code cleanup, README, setup and limitations |
| 07 | Complete application demonstration and final submission |
