# API Specification

Base URL for local development: `http://127.0.0.1:8000`

The API uses JSON request and response bodies. The contracts below are the implementation target for Blocks 02–04.

## 1. POST `/tickets/analyze`

Accept a customer message, analyze it, persist the result and return the saved ticket.

**Request**

```json
{
  "message": "I was charged twice for my subscription. Please check this."
}
```

**Successful response: `201 Created`**

```json
{
  "id": 1,
  "ticket_ref": "7d277e5a-cbbb-4f5b-a8e8-a1f3b7cbf0b6",
  "message": "I was charged twice for my subscription. Please check this.",
  "category": "Billing",
  "priority": "High",
  "sentiment": "Negative",
  "intent": "report_duplicate_charge",
  "response_draft": "Thank you for letting us know. We understand your concern about a possible duplicate charge. A support specialist will need to review the billing details before we can confirm what happened or discuss the available next steps.",
  "needs_human_review": true,
  "review_reason": "Possible duplicate charge requires billing verification.",
  "ai_provider": "configured-provider",
  "ai_model": "configured-model",
  "created_at": "2026-12-02T07:00:00Z"
}
```

The example is illustrative; the actual classification and timestamp depend on the submitted message and runtime.

**Validation / errors**

- `422 Unprocessable Entity`: missing, empty, whitespace-only or over-limit message.
- `503 Service Unavailable`: AI provider unavailable and no safe analysis can be produced.
- `500 Internal Server Error`: unexpected server-side failure. Do not expose secrets or stack traces in the response.

## 2. GET `/tickets`

Return persisted tickets, newest first.

**Query parameters**

- `skip`: integer, default `0`, minimum `0`.
- `limit`: integer, default `50`, range `1–100`.
- `category`: optional category filter.
- `priority`: optional priority filter.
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

## 3. GET `/tickets/{id}`

Retrieve one ticket by its integer database ID.

- `200 OK`: returns one ticket using the same ticket object schema as `POST /tickets/analyze`.
- `404 Not Found`: no ticket exists with that ID.
- `422 Unprocessable Entity`: path ID is not a valid positive integer.

## 4. GET `/health`

Check application availability and database connectivity.

**Healthy response: `200 OK`**

```json
{
  "status": "ok",
  "database": "ok"
}
```

**Database unavailable:** return `503 Service Unavailable` with a safe status payload.

## 5. Controlled values

- `category`: `Billing`, `Technical Support`, `Account`, `General Inquiry`, `Other`
- `priority`: `Low`, `Medium`, `High`, `Critical`
- `sentiment`: `Positive`, `Neutral`, `Negative`, `Mixed`

## 6. Implementation notes

- The Pydantic response model is the authoritative shape for successful responses.
- Store a ticket only after the analysis has passed output validation, or explicitly store a marked failure state if that policy is deliberately implemented and documented.
- Do not automatically send `response_draft` to the customer. The application only drafts a response for agent review.
- Never return API keys, provider credentials, hidden prompts or raw internal exception details.
