# Block 04 — Frontend & System Integration Evidence

**Milestone:** Block 04 — Frontend & System Integration  
**Required target:** 4:15 PM  
**Frontend:** Responsive HTML, CSS and vanilla JavaScript, served by FastAPI  
**Data source:** Existing FastAPI endpoints and the configured SQLite database

## Assignment requirements implemented

| Assignment requirement | Implementation | Verification |
|---|---|---|
| Functional ticket dashboard | `app/static/index.html`, `dashboard.css`, `dashboard.js` | Dashboard route and static asset tests; candidate-side browser demonstration |
| Frontend connected to backend APIs | Dashboard calls `GET /health`, `GET /tickets?skip=0&limit=100`, and `POST /tickets/analyze` | Static integration test plus live browser run against the same-origin API |
| Ticket statistics | Total records, completed analyses, High/Critical tickets and human-review count | Derived from returned API ticket records; displayed in metric cards |
| Category breakdown | Counts for Billing, Technical Support, Account, General Inquiry and Other | Derived from analyzed records returned by the API |
| High-priority ticket visibility | High and Critical records are counted, and priority is shown per row and in ticket detail | Browser inspection of actual ticket data |
| Customer messages | Searchable recent-ticket table and selected-ticket inspector | Ticket data rendered from API responses |
| Generated responses | Selected-ticket response draft and copy action | Browser inspection and copy interaction |
| Human-review status | Review column and reason callout in ticket inspector | Browser inspection of real records |
| Frontend-backend integration | Same-origin static serving avoids a separate frontend server and CORS setup | FastAPI TestClient route/asset tests; candidate runs dashboard in browser |

## Dashboard functionality

- Responsive overview with four operational metrics.
- Category and priority breakdowns based on live ticket records.
- Ticket search across ID, reference, customer message and AI intent.
- Category, priority and human-review filters, plus a clear-filters action.
- Ticket inspector showing analysis status, category, priority, sentiment, prompt-injection flag, customer message, AI intent, review reason, generated response draft, provider/model and created time.
- Copy response-draft interaction.
- New-ticket dialog that submits to the existing `POST /tickets/analyze` endpoint and refreshes the dashboard after the API returns.
- API/database health indicator, refresh control, loading/empty/error states.
- Safe DOM rendering: API-derived strings use `textContent`; they are not interpolated as HTML.

## Run and demonstrate on Windows PowerShell

Activate the existing virtual environment and start FastAPI:

```powershell
cd "E:\AI-Powered-Support-Ticket-Intelligence-System"
.\.venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --host 127.0.0.1 --port 8003
```

Open the dashboard at `http://127.0.0.1:8003/`. The same application serves the API and frontend. The existing API documentation remains at `http://127.0.0.1:8003/docs`.

For a concise demonstration:

1. Show the service-health indicator and dashboard metric cards.
2. Show category and priority breakdowns using the existing stored tickets.
3. Search for a ticket and filter by category, priority or human-review status.
4. Select a billing/account ticket and show the customer message, AI classification, review reason and response draft.
5. Demonstrate the copy-draft control.
6. Optionally create one new synthetic ticket using **New ticket**. This submits a real request to the configured Anthropic provider and may consume API credits. Do not use real customer personal data.

Capture screenshots or a short screen recording from the browser for the milestone submission. Screenshots are candidate-side evidence and are not claimed as captured by the development test environment.

## Automated regression verification

Command:

```powershell
python -m pytest -v
```

Development workspace result after Block 04 integration: **41 passed**. This includes the Block 02 API/database tests, Block 03 mocked AI and migration tests, and Block 04 dashboard route, static asset and API-wiring tests. The tests do not call Anthropic or consume API credits.

## Known limits

- The dashboard fetches the latest 100 tickets per request because the current list API caps `limit` at 100. The total record count is still displayed, and the dashboard notes when only the latest 100 are loaded. Full server-side paging can be added if ticket volume grows.
- The category and priority charts summarize the loaded records, not a database-wide aggregate if more than 100 tickets exist.
- Authentication and role-based access are not implemented in this milestone; run the application in a trusted local/development environment only.
- Response drafts are displayed and can be copied; the dashboard does not send customer messages.
- A new-ticket submission invokes live AI analysis and can incur Anthropic API usage charges.


## Candidate-side browser verification (2 December 2026)

The candidate confirmed that the dashboard opened successfully in the local browser after resolving a stale/occupied port issue. The route was separately verified with FastAPI TestClient (`200 OK`, `text/html; charset=utf-8`, dashboard HTML present). The final browser session used a fresh local server process on port 8004. A screenshot still needs to be captured by the candidate and saved under `docs/evidence/` before the final evidence package is considered complete.
