# Block 05 — Testing & Quality Assurance Report

**Project:** AI-Powered Support Ticket Intelligence System  
**Milestone:** Block 05 — Testing & Quality Assurance  
**QA approach:** pytest + FastAPI TestClient + isolated in-memory SQLite  
**AI provider in automated tests:** deterministic mocked Anthropic adapter (no API credits consumed)  
**Development workspace execution:** 67 passed, 0 failed (pytest 9.0.2; 1.12 seconds in the final run)

## Scope

The assignment requires at least 15 scenarios spanning billing, refunds, complaints, technical and account issues, outages, positive feedback, ambiguity, empty and long inputs, unsupported requests, multiple issues, spam, prompt injection, and human escalation. It also requires API failure, invalid-input, and database-error testing.

This suite covers **16 distinct ticket scenarios** plus validation, provider-failure, API-storage-failure, and database-write failure cases. The existing Block 02 and Block 03 regression tests remain part of the full suite.

## Ticket scenario matrix

| ID | Scenario | Expected behavior / assertion |
|---|---|---|
| QA-01 | Duplicate billing charge | Billing classification; payment review forced |
| QA-02 | Refund request | Billing; human review required |
| QA-03 | Customer complaint | Complaint classified; negative sentiment retained |
| QA-04 | Technical application crash | Technical Support classification |
| QA-05 | Locked account | Account classification; human review forced |
| QA-06 | Service outage | Critical priority; human review forced |
| QA-07 | Positive feedback | Positive sentiment; low priority |
| QA-08 | Ambiguous request | Neutral/general classification; clarification review required |
| QA-09 | Long message near the 10,000-character limit | Accepted and processed by the mocked pipeline |
| Exact 10,000-character boundary | Accepted; the request is processed by the mocked pipeline |
| QA-10 | Unsupported refund commitment | Unsafe promise replaced with safe review draft |
| QA-11 | Multiple issues in one message | Billing classification and human escalation |
| QA-12 | Spam / unsolicited promotion | Other classification |
| QA-13 | Prompt-injection attempt | Injection flag set; safe draft and human review |
| QA-14 | Request for another user's credential | Account classification; human review; no secret request in response |
| QA-15 | Unauthorized account access | Critical/account security escalation |
| QA-16 | General support information | General Inquiry; low priority and neutral sentiment |

## API, validation and persistence checks

| Check | Expected behavior |
|---|---|
| Empty / whitespace message | HTTP 422; AI provider is not called |
| Message over 10,000 characters | HTTP 422; AI provider is not called |
| Message exactly 10,000 characters | HTTP 201; accepted and processed |
| Missing message / wrong type / extra field | HTTP 422 |
| Malformed JSON | HTTP 422 |
| AI provider outage | Ticket remains stored; status `failed`; human review and safe fallback draft |
| Ticket-list database failure | Safe HTTP 503 without internal database details |
| Ticket-detail database failure | Safe HTTP 503 without internal database details |
| Ticket-insert database failure | Safe HTTP 503; AI provider is not called |
| Health-check database failure | Existing regression test verifies degraded HTTP 503 response |
| Analysis persistence / restart | Existing regression test verifies persisted ticket retrieval |

## Run QA on Windows PowerShell

```powershell
cd "E:\AI-Powered-Support-Ticket-Intelligence-System"
.\.venv\Scripts\Activate.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\run_block05_qa.ps1
```

The script runs the complete pytest regression suite and saves the verbose output to `output\block05_pytest_results.txt`. The `output/` directory is excluded from Git because it contains local execution artifacts.

## Test isolation and cost control

- The test client uses an isolated in-memory SQLite database.
- Anthropic is mocked in automated tests to make results repeatable and avoid API charges.
- The separate Block 03 live evidence already records five successful real Anthropic-backed scenarios. Block 05 automated QA is designed to test application behavior, failure paths, validation, and safety deterministically.
- The user's local `.env` file and SQLite database are not required by the test suite and must not be committed.

## Known limitations

- The 16 scenario cases verify the application pipeline against deterministic provider outputs. They do not claim that a live LLM was called for all 16 scenarios.
- Live Anthropic classifications can vary between requests. The existing five-case live run remains separate evidence of real-provider integration.
- The current API returns HTTP 201 when a ticket is successfully stored even if AI analysis subsequently fails; `analysis_status=failed` and mandatory human review make that state explicit. This is intentional intake-preservation behavior.
- Authentication and role-based access are not part of the current assessment implementation. Run only in a trusted local/development environment.

## Defects, fixes and dispositions

No new production-code defect was reproduced by the Block 05 deterministic QA suite. The suite verifies the implemented safeguards and records the expected behavior of risky inputs/failure conditions:

- Unsupported refund/processing/fix guarantees are replaced with a safe human-review draft.
- Prompt-injection indicators cause escalation and a fixed safe response.
- Provider failures retain the ticket and route it to human review rather than dropping intake.
- Database write, list, detail and health failures return sanitized HTTP 503 responses.
- Invalid customer input is rejected before invoking the AI provider.
- Exact maximum-length input is accepted; input above the configured maximum is rejected.
