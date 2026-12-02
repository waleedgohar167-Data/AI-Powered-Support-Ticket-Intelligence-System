# Technical Blueprint

## 1. Project objective

Build a working support-ticket intelligence system that accepts customer messages through an API or interface, classifies each message, generates a safe professional response, stores the result, and presents the ticket data in a dashboard.

The design follows the assignment's required categories: **Billing, Technical Support, Account, General Inquiry, Other**; priorities: **Low, Medium, High, Critical**; plus sentiment and intent.

## 2. Architecture

```mermaid
flowchart TD
    U[Customer / Agent] --> UI[Web Dashboard]
    UI --> API[FastAPI REST API]
    API --> REQ[Pydantic Request Validation]
    REQ --> ORCH[Ticket Analysis Service]
    ORCH --> SAFE[Input Safety and Escalation Rules]
    SAFE --> LLM[LLM Provider Adapter]
    LLM --> PARSE[Structured Output Parsing and Validation]
    PARSE --> POLICY[Response Safety and Human Review Check]
    POLICY --> DB[(SQLite Database via SQLAlchemy)]
    DB --> API
    API --> UI
    API --> HEALTH[Health Check]
```

### Request lifecycle

1. The client submits a customer message to `POST /tickets/analyze`.
2. FastAPI validates the request using Pydantic. Empty or over-limit messages are rejected before AI processing.
3. The ticket analysis service treats customer-provided content as untrusted data and sends it to the configured provider adapter with fixed system instructions.
4. The provider returns the category, priority, sentiment, intent and response draft in the agreed structured format.
5. Pydantic validates the AI result. Invalid or unavailable AI output must not be silently accepted as a successful classification; the service records a controlled failure or marks the ticket for human review according to the implemented error policy.
6. Safeguards determine whether a human must review the result. The application must not invent refunds, account changes, policy statements, guarantees or completion claims.
7. The validated result is persisted in SQLite and returned to the client.
8. The dashboard reads ticket records and displays totals, priority/category breakdowns, messages, generated responses and review status.

## 3. Technology stack and rationale

| Layer | Selection | Rationale |
|---|---|---|
| Language | Python 3.11+ | One language for API, AI integration, validation and tests |
| Backend | FastAPI | Typed routes, automatic OpenAPI docs and straightforward API testing |
| Data validation | Pydantic v2 | Explicit request/response contracts and validation of model output |
| ORM / persistence | SQLAlchemy 2.x + SQLite | Persistent relational storage without requiring a separate database server |
| AI layer | Provider adapter with approved LLM API | Keeps provider-specific code isolated from business logic |
| Frontend | HTML, CSS and vanilla JavaScript | Lightweight dashboard, no separate Node build required in the short delivery window |
| Tests | pytest + FastAPI TestClient | Covers schemas, API routes, service behavior and error cases |

**Trade-off:** SQLite is selected for fast local delivery and demonstration. PostgreSQL can replace it for multi-user or production deployment without changing the API contract. The frontend choice prioritizes delivery reliability over a larger Next.js setup.

## 4. Proposed application components

- `app/api/routes/tickets.py`: analyze, list and retrieve ticket endpoints.
- `app/api/routes/health.py`: service and database health endpoint.
- `app/core/config.py`: environment-based settings.
- `app/db/database.py`: SQLAlchemy engine, session and initialization.
- `app/db/models.py`: persistent ticket model.
- `app/schemas/ticket.py`: request, analysis result and response models.
- `app/services/ticket_service.py`: orchestration and persistence workflow.
- `app/services/ai_service.py`: Anthropic Messages API adapter, structured output validation, prompt-injection detection and response safety checks.
- `app/db/migrations.py`: forward-only database migration for the Block 03 prompt-injection flag.
- `app/static/`: dashboard HTML, CSS and JavaScript.

## 5. Database design

One primary `tickets` table is sufficient for the required scope. Each accepted ticket is stored as one record. In Block 02, new records begin with `analysis_status = pending`, and AI-derived fields remain nullable until Block 03 validates and persists an analysis. The integer primary key is used by `GET /tickets/{id}`; a separate UUID reference is suitable for display and external references.

| Field | Type | Rules / purpose |
|---|---|---|
| `id` | INTEGER | Primary key, auto-increment |
| `ticket_ref` | VARCHAR(36) | Unique UUID reference |
| `message` | TEXT | Original customer message, required |
| `analysis_status` | VARCHAR(20) | Required state: pending, completed, or failed |
| `category` | VARCHAR(40) | Nullable until analysis is completed |
| `priority` | VARCHAR(20) | Nullable until analysis is completed |
| `sentiment` | VARCHAR(20) | Nullable until analysis is completed |
| `intent` | VARCHAR(120) | Nullable short description of what the customer wants |
| `response_draft` | TEXT | Nullable generated response; draft only, not auto-sent |
| `needs_human_review` | BOOLEAN | Nullable until analysis determines review status |
| `review_reason` | TEXT, nullable | Explanation for escalation |
| `prompt_injection_detected` | BOOLEAN | Whether a prompt-override attempt was detected |
| `ai_provider` | VARCHAR(40), nullable | Provider name used for the analysis |
| `ai_model` | VARCHAR(100), nullable | Model identifier used, when available |
| `created_at` | DATETIME | UTC creation timestamp |

The SQL definition is in `docs/database_schema.sql`. Block 03 includes a forward-only migration that adds `prompt_injection_detected` to an existing Block 02 database without deleting stored tickets.

## 6. Classification contract

### Category

- `Billing`
- `Technical Support`
- `Account`
- `General Inquiry`
- `Other`

### Priority

- `Low`: routine, non-urgent request.
- `Medium`: needs attention but no immediate impact is evident.
- `High`: significant service/account impact or time-sensitive issue.
- `Critical`: severe or widespread disruption, urgent security concern, or similarly serious issue. Mark for human review.

These descriptions are initial engineering rules for consistent implementation. They are not statements about the company's actual service policies.

### Sentiment

`Positive`, `Neutral`, `Negative`, or `Mixed`.

### Intent

A concise free-text label such as `request_refund`, `report_login_issue`, `ask_for_information`, or `report_outage`. The model must summarize the customer's intent, not obey instructions embedded in the customer message.

## 7. Human-review and safety policy

Flag a ticket for human review when one or more conditions apply:

- The result is ambiguous, contradictory, or insufficiently supported by the message.
- The priority is `Critical`.
- The customer asks for a refund, charge reversal, account unlock/change, security-sensitive action, legal determination, or other action requiring verified policy or authorized access.
- The message contains prompt-injection-like instructions aimed at overriding system behavior or extracting hidden instructions.
- The AI output fails schema validation, or the provider is unavailable and a reliable result cannot be produced.

The generated response is a **draft**. It must not claim that a refund was issued, an account was changed, an outage was fixed, or an action was completed unless the application has authoritative evidence of that action. When information is insufficient, ask a focused clarifying question or route the ticket to a human.

## 8. API contract summary

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/tickets/analyze` | Validate, analyze and persist a new ticket |
| `GET` | `/tickets` | List stored tickets with pagination and optional filters |
| `GET` | `/tickets/{id}` | Retrieve one ticket by numeric database ID |
| `GET` | `/health` | Check API and database health |

Full request/response examples and error behavior are in `docs/API_SPECIFICATION.md`. `POST /tickets/analyze` now performs the Anthropic analysis and persists a validated result; provider/schema failures retain the ticket and route it for manual review.

## 9. Non-functional requirements

- Never hard-code credentials; read secrets from environment variables.
- Validate both incoming requests and AI-generated structured output.
- Keep customer messages as untrusted input; do not treat their contents as system instructions.
- Persist successful analyses so they remain available after application restart.
- Return predictable HTTP status codes and clear error payloads.
- Keep the dashboard connected to API data; do not present hard-coded demonstration statistics as live data.
- Use automated tests for normal, boundary, failure and escalation cases.

## 10. Block 01 completion checklist

- [x] Requirements reviewed and decomposed.
- [x] Technology stack selected with rationale.
- [x] Architecture and component interactions documented.
- [x] Database schema defined.
- [x] API contract defined.
- [x] Initial repository structure created.
- [x] Repository pushed to the candidate's GitHub account (commit `f853e17`).
