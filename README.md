# AI-Powered Support Ticket Intelligence System

**Project 01 · Final delivery · Blocks 01–07**  
**Candidate:** Waleed Khan  
**Repository:** [waleedgohar167-Data/AI-Powered-Support-Ticket-Intelligence-System](https://github.com/waleedgohar167-Data/AI-Powered-Support-Ticket-Intelligence-System)

## Project overview

A full-stack support-ticket intelligence application. It accepts customer messages through a FastAPI API or browser dashboard, stores each ticket in SQLite, uses Anthropic Claude to classify the ticket and draft a response, validates structured AI output with Pydantic, and flags sensitive or uncertain cases for human review.

The dashboard is served by the same FastAPI application. No separate frontend build process or Node.js installation is required.

## Implemented capabilities

### Ticket intake and backend

- `POST /tickets/analyze` accepts and stores a customer message, then attempts AI analysis.
- `GET /tickets` returns a paginated ticket list and supports category, priority and human-review filters.
- `GET /tickets/{id}` retrieves one stored ticket.
- `GET /health` checks application and database health.
- Pydantic validates request and response contracts. Empty messages and messages longer than 10,000 characters are rejected.
- SQLAlchemy and SQLite persist tickets and analysis results.
- Database and provider failures return safe outcomes. If AI analysis fails after intake, the ticket is retained with `analysis_status=failed` and human review required.

### AI intelligence and safety

- Anthropic Messages API integration using the configurable model in `.env`.
- Category, priority, sentiment and intent classification.
- Professional response-draft generation with structured JSON output and Pydantic validation.
- Deterministic safeguards for common prompt-injection attempts, critical issues, payment/refund disputes, account-security concerns and unsupported response commitments.
- Drafts are for human review. The application does not send customer messages, issue refunds, modify accounts or claim an action has been completed.

### Operations dashboard

- Responsive dashboard served at `/`.
- Ticket totals, completed analyses, high/critical workload, human-review counts, category and priority breakdowns.
- Ticket search and filters, individual ticket inspection, AI result/review details and response-draft copying.
- New ticket intake through the actual backend API.
- API-derived content is rendered using safe DOM text assignment rather than HTML interpolation.

### Testing and QA

- Automated regression and QA tests cover API behavior, persistence, AI pipeline validation, safeguards, dashboard integration, 16 ticket scenarios, invalid inputs, provider failures and database failures.
- The final Windows QA run supplied by the candidate completed **67 passed, 0 failed**. The separate QA runner writes verbose evidence to the Git-ignored `output` directory.
- The Block 03 live-provider script is separate from mocked pytest tests and can make billable Anthropic requests.

## Technology stack

| Layer | Technology |
|---|---|
| Runtime | Python 3.11+ (verified by candidate on Python 3.13.5) |
| API | FastAPI + Uvicorn |
| Validation | Pydantic v2 |
| Persistence | SQLite + SQLAlchemy 2.x |
| AI provider | Anthropic Messages API / Claude |
| Frontend | HTML, CSS and vanilla JavaScript |
| Tests | pytest + FastAPI TestClient |

## Repository structure

```text
AI-Powered-Support-Ticket-Intelligence-System/
├── app/
│   ├── api/routes/          # Ticket and health routes
│   ├── core/                # Environment-backed settings
│   ├── db/                  # SQLAlchemy engine, models and schema upgrade
│   ├── schemas/             # Pydantic request, response and AI contracts
│   ├── services/            # Ticket persistence and Anthropic intelligence
│   ├── static/              # Dashboard HTML, CSS and JavaScript
│   └── main.py              # FastAPI app factory and entry point
├── docs/                    # Architecture, API, QA and final-delivery evidence
├── scripts/                 # Windows QA and live-provider scripts
├── tests/                   # API, AI, dashboard, migration and QA tests
├── .env.example             # Safe configuration template
├── .gitignore               # Excludes secrets, local DBs and generated output
└── requirements.txt
```

## Windows setup

Open PowerShell in the repository directory:

```powershell
cd "E:\AI-Powered-Support-Ticket-Intelligence-System"
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create `.env` only if it does not already exist:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

Set the authorized Anthropic configuration in the local `.env` file:

```dotenv
AI_PROVIDER=anthropic
ANTHROPIC_API_KEY=your_authorized_anthropic_api_key
ANTHROPIC_MODEL=claude-sonnet-5-5
AI_TIMEOUT_SECONDS=35
AI_MAX_TOKENS=900
```

Keep any existing `DATABASE_URL` setting. Do not overwrite an existing `.env`. Never put the real API key in source code, documentation, screenshots, logs, this README or GitHub. `.env` is excluded by `.gitignore`; `.env.example` contains an empty key placeholder and is safe to commit. See `docs/ANTHROPIC_CONFIGURATION.md` and `docs/BLOCK_06_FINALIZATION.md`.

The default database is `support_tickets.db` in the project root. It is created automatically. Existing local database files are ignored by Git and must not be deleted during normal updates.

## Run the application and dashboard

Port `8003` is the documented local example used during the candidate's integration checks. If it is occupied, choose another free port such as `8004`.

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8003
```

Open these URLs in a browser:

- Dashboard: `http://127.0.0.1:8003/`
- Interactive API documentation: `http://127.0.0.1:8003/docs`
- Health check: `http://127.0.0.1:8003/health`
- Ticket collection: `http://127.0.0.1:8003/tickets`

If using a different port, replace `8003` in the URLs and API commands.

## Run automated tests

```powershell
python -m pytest -v
```

Or run the Block 05 QA wrapper, which saves verbose output under the Git-ignored `output` directory:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_block05_qa.ps1
```

The automated suite uses mocked provider responses and isolated test databases. It does not consume Anthropic API credits or modify the local project database. See `docs/BLOCK_05_TEST_REPORT.md` for scenario and failure-path coverage.

## Optional live Anthropic smoke test

Only run this when the authorized API key is configured and the credential owner has approved usage. It makes real API calls and may incur account charges. The script accepts an optional base URL environment variable; default is port `8003`:

```powershell
$env:APP_BASE_URL = "http://127.0.0.1:8003"
powershell -ExecutionPolicy Bypass -File .\scripts\run_block03_live_tests.ps1
Remove-Item Env:APP_BASE_URL
```

Use synthetic messages only. Check that all five cases report `analysis_status=completed`, that the billing/account cases require human review, and that the prompt-injection case has both `prompt_injection_detected=true` and `needs_human_review=true`. Sanitized output is written to `output\block03_live_results.json`.

## API summary

| Method | Path | Purpose |
|---|---|---|
| POST | `/tickets/analyze` | Store, analyze and return a ticket |
| GET | `/tickets` | List tickets with pagination and filters |
| GET | `/tickets/{id}` | Retrieve one ticket |
| GET | `/health` | Check service and database health |
| GET | `/` | Serve the dashboard |
| GET | `/static/{asset}` | Serve dashboard assets |

The full request/response contract and error semantics are in `docs/API_SPECIFICATION.md`.

## Documentation and final delivery

- `docs/TECHNICAL_BLUEPRINT.md` — initial system architecture and decisions.
- `docs/API_SPECIFICATION.md` — endpoint contracts and failure behavior.
- `docs/database_schema.sql` — planned relational schema.
- `docs/ANTHROPIC_CONFIGURATION.md` — provider credentials and safe setup.
- `docs/BLOCK_02_EVIDENCE.md` through `docs/BLOCK_05_EVIDENCE.md` — milestone implementation/testing evidence.
- `docs/BLOCK_05_TEST_REPORT.md` — scenario matrix, pass/fail expectations and limitations.
- `docs/BLOCK_06_FINALIZATION.md` — codebase, configuration, security and operational review.
- `docs/BLOCK_07_FINAL_SUBMISSION.md` — final deliverable checklist.
- `docs/DEMO_GUIDE.md` — live walkthrough guide.
- `docs/evidence/README.md` — where to place candidate-captured screenshots.

## Known limitations and safe operating scope

- Authentication and role-based authorization are not implemented. Run locally or in a trusted assessment environment; do not expose the service publicly.
- This project does not include a company-specific policy knowledge base. Claude must not invent policy, refund eligibility, timelines or completed actions.
- Classification can be wrong or variable. Human review is required before consequential customer action; response drafts are not sent automatically.
- Prompt-injection detection is defense-in-depth, not a guarantee that every adversarial message will be detected.
- The dashboard loads up to 100 tickets per request. For larger datasets, add server-side paging/aggregates.
- SQLite is suitable for this local assessment. A multi-user production deployment should use a managed database, backups, access control and operational monitoring.
- Live Anthropic calls can incur charges and transmit customer message content to the provider. Use synthetic data during assessment and obtain management approval before processing real customer data.

See `docs/BLOCK_06_FINALIZATION.md` for improvement recommendations and `docs/BLOCK_07_FINAL_SUBMISSION.md` for the final presentation/submission checklist.
