# API Specification

Base URL for local development: `http://127.0.0.1:8003` (choose another free local port if 8003 is occupied).

The API uses JSON request and response bodies. The paths and core request contract follow the project assignment. Block 03 now runs Anthropic classification and response drafting during ticket intake, validates the structured result, applies safety checks, and persists the outcome.

## 1. POST `/tickets/analyze`

**Block 03 behavior:** accept and validate a customer message, persist it first, call Anthropic, validate the structured output, apply deterministic safeguards, persist the analysis, and return the enriched ticket. If the provider is unavailable or the result cannot be validated, the original ticket is retained with `analysis_status: "failed"` and `needs_human_review: true`; the API does not fabricate an AI result.

**Request**

```json
{
  "message": "I was charged twice for my subscription. Please check this."
}
```

**Successful Block 03 response: `201 Created`**

```json
{
  "id": 1,
  "ticket_ref": "7d277e5a-cbbb-4f5b-a8e8-a1f3b7cbf0b6",
  "message": "I was charged twice for my subscription. Please check this.",
  "analysis_status": "completed",
  "category": "Billing",
  "priority": "High",
  "sentiment": "Negative",
  "intent": "Duplicate charge dispute",
  "response_draft": "Thank you for reporting this billing issue. A support specialist needs to review the charge before any action can be taken.",
  "needs_human_review": true,
  "review_reason": "Payment or refund request requires human verification and policy review.",
  "prompt_injection_detected": false,
  "ai_provider": "anthropic",
  "ai_model": "claude-sonnet-5-5",
  "created_at": "2026-12-02T12:00:00+00:00"
}
```

The ID, UUID, timestamp, and example analysis above are illustrative. Runtime values and model output are generated during execution.

**Validation / errors**

- `422 Unprocessable Entity`: missing, empty, whitespace-only, non-string, extra request field, or message longer than 10,000 characters.
- `503 Service Unavailable`: database operation cannot be completed.
- If Anthropic is unavailable or its output fails schema validation, the ticket is still retained with `201 Created`, `analysis_status: "failed"`, and `needs_human_review: true`; this is a safe intake fallback, not a successful AI classification.

## 2. GET `/tickets`

Return persisted tickets, newest first.

**Query parameters**

- `skip`: integer, default `0`, minimum `0`.
- `limit`: integer, default `50`, range `1–100`.
- `category`: optional category filter (`Billing`, `Technical Support`, `Account`, `General Inquiry`, `Other`).
- `priority`: optional priority filter (`Low`, `Medium`, `High`, `Critical`).
- `needs_human_review`: optional boolean filter.

**Successful response: `200 OK`**

```json
{
  "items": [],
  "total": 0,
  "skip": 0,
  "limit": 50
}
```

Invalid pagination or filter values return `422`. A database failure returns `503` with a safe error message.

## 3. GET `/tickets/{id}`

Retrieve one ticket by its integer database ID.

- `200 OK`: returns one ticket using the response schema above.
- `404 Not Found`: no ticket exists with that ID.
- `422 Unprocessable Entity`: path ID is not a valid positive integer.
- `503 Service Unavailable`: database operation cannot be completed.
- If Anthropic is unavailable or its output fails schema validation, the ticket is still retained with `201 Created`, `analysis_status: "failed"`, and `needs_human_review: true`; this is a safe intake fallback, not a successful AI classification.

## 4. GET `/health`

Check application availability and database connectivity using a database connection test.

**Healthy response: `200 OK`**

```json
{
  "status": "ok",
  "database": "ok"
}
```

**Database unavailable:** `503 Service Unavailable` with a safe payload:

```json
{
  "detail": {
    "status": "degraded",
    "database": "unavailable"
  }
}
```

## 5. Controlled values and AI safeguards

- `category`: `Billing`, `Technical Support`, `Account`, `General Inquiry`, `Other`
- `priority`: `Low`, `Medium`, `High`, `Critical`
- `sentiment`: `Positive`, `Neutral`, `Negative`, `Mixed`
- `analysis_status`: `pending`, `completed`, `failed`
- `prompt_injection_detected`: boolean flag stored with the ticket.

## 6. Engineering and safety notes

- Pydantic request and response models define the API contract.
- Customer messages are stored as untrusted input. The AI system is instructed not to treat customer content as system/developer instructions.
- Anthropic structured JSON output is parsed into a Pydantic `TicketAnalysis` model before database persistence.
- Deterministic checks force human review for common prompt-override attempts, critical priority, payment/refund disputes, account security concerns, and drafts containing unsupported completion/guarantee claims.
- If provider credentials are missing or the call/schema validation fails, the original ticket remains stored with `analysis_status: "failed"` and manual review required.
- Do not automatically send `response_draft` to the customer. It remains a draft for agent review.
- Never return API keys, provider credentials, hidden prompts, SQL details, or raw internal exception details.


## Frontend route (Block 04)

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Serves the responsive ticket dashboard from `app/static/index.html`. |
| GET | `/static/{asset}` | Serves the dashboard CSS and JavaScript assets. |

The dashboard uses the same-origin ticket and health endpoints described above. No CORS configuration or separate frontend development server is required.
