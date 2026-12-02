# Final Demonstration Guide

## Before the review

1. Confirm the local `.env` contains an authorized key and is ignored by Git.
2. Activate `.venv`.
3. Run `python -m pytest -q` and confirm the full suite passes.
4. Start the application on an available local port, using 8003 by default.
5. Open the dashboard and `/health` before beginning the demonstration.
6. Use existing synthetic ticket records. Avoid real customer data and unnecessary live provider calls.

## Five-minute walkthrough

| Time | Demonstration | Technical point |
|---:|---|---|
| 0:00–0:30 | Start app; open dashboard and health | FastAPI application and database health |
| 0:30–1:15 | Show overview metrics and category/priority charts | Dashboard reads live API data |
| 1:15–2:00 | Search/filter and open a billing ticket | API-backed filtering and ticket detail |
| 2:00–2:45 | Show a locked-account ticket | Account/security escalation and human-review reason |
| 2:45–3:30 | Show prompt-injection ticket | Untrusted input, detection flag and safe fallback draft |
| 3:30–4:15 | Show response-draft copy action | Draft is reviewed by an agent, not automatically sent |
| 4:15–5:00 | Explain architecture, tests and limitations | Engineering ownership and production gaps |

## Useful commands

```powershell
# Start local app (use 8004 if 8003 is occupied)
python -m uvicorn app.main:app --host 127.0.0.1 --port 8003

# Health check from another PowerShell window
Invoke-RestMethod http://127.0.0.1:8003/health

# Full automated regression suite
python -m pytest -v

# Repeatable QA report
powershell -ExecutionPolicy Bypass -File .\scripts\run_block05_qa.ps1
```

## Likely technical-review questions

**Why persist before the AI call?** So customer intake is not lost if the external provider is unavailable. Failed analyses remain visible and require human review.

**How is AI output validated?** The application requests structured JSON and validates it against the `TicketAnalysis` Pydantic model before saving it.

**How is prompt injection handled?** Customer text is treated as untrusted content, common override attempts are detected, and flagged cases are escalated with a safe response draft.

**Does the system send a response to the customer?** No. It creates a draft for a support agent to inspect and copy.

**Can this be exposed publicly?** Not in its current form. Authentication, authorization, production data controls and deployment hardening are not implemented.

**What do the automated tests prove?** They verify application behavior against deterministic mocked AI responses and isolated databases. The five live Anthropic tests are separate evidence of real provider connectivity, not part of every automated QA case.
