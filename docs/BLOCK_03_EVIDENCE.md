# Block 03 — AI Integration & Intelligence Layer Evidence

**Milestone:** Block 03 — AI Integration & Intelligence Layer  
**Required target:** 3:15 PM  
**Provider:** Anthropic Messages API  
**Model setting:** `ANTHROPIC_MODEL` (default: `claude-sonnet-5-5`)

## Implemented requirements

| Assignment requirement | Implementation | Verification approach |
|---|---|---|
| Integrate an LLM API | `app/services/ai_service.py` calls Anthropic Messages API | Candidate-side live API smoke test with authorized `.env` key |
| Category classification | `Billing`, `Technical Support`, `Account`, `General Inquiry`, `Other` | Five structured pipeline scenarios |
| Priority classification | `Low`, `Medium`, `High`, `Critical` | Scenario tests and response contract |
| Sentiment and intent | `Positive`, `Neutral`, `Negative`, `Mixed`, plus short intent label | Scenario tests and response contract |
| Response generation | Safe, concise customer response draft | Draft-safety checks; no automatic sending |
| Structured output | Anthropic JSON Schema output + Pydantic `TicketAnalysis` validation | Schema contract tests and validation failure handling |
| Escalation | Critical, payment/refund, account security, ambiguity/provider failure, and detected injection route to human review | Targeted tests |
| Prompt-injection handling | Customer message treated as untrusted data; known override patterns trigger review | Prompt-injection test and deterministic safety rule |
| Draft text quality | Prompt requires standard spacing; deterministic post-processing repairs common fused words and missing punctuation spaces | Response-normalization unit tests |
| Sentiment consistency | Clear adverse experiences (duplicate charges, app crashes, account lockouts) are normalized to Negative when the model returns Neutral | Adverse-experience and neutral-inquiry unit tests |

## Five required successful scenario tests

The test suite uses deterministic mocked provider results so the automated suite does not consume API credits or require a real key. It verifies the application pipeline, persistence, and output contract. A separate live smoke test below verifies the real Anthropic account integration in the candidate's Windows environment.

1. Duplicate charge: Billing / High / Negative / human review.
2. Mobile app crash: Technical Support / Medium / Negative.
3. Locked account: Account / High / Negative / deterministic human review.
4. Support-process question: General Inquiry / Low / Neutral.
5. Positive customer feedback: Other / Low / Positive.

See `docs/STRUCTURED_OUTPUT_EXAMPLES.md` for five illustrative structured result examples. They document expected output shape and safety behavior; actual provider results must be captured from the live script.

## Security and response safeguards

- Ticket text is JSON-encoded as untrusted user data and never inserted into the system prompt.
- The system prompt forbids following prompt overrides, revealing hidden instructions or credentials, claiming to perform account/payment actions, inventing policy, or promising outcomes/timelines.
- Deterministic prompt-injection patterns force `prompt_injection_detected=true` and `needs_human_review=true`.
- Payment/refund disputes and account-security/access cases require human review.
- Critical tickets require human review.
- Unsupported refund/completion/guarantee claims in a draft are replaced with a neutral human-review draft.
- Provider or structured-output failures do not fabricate a classification; the ticket is retained with `analysis_status=failed` and human review required.
- The response remains a draft and is never sent automatically.

## Automated test command

```powershell
python -m pytest -v
```

Development workspace result after quality fixes: **37 passed**. The suite contains Block 02 regression tests and Block 03 provider-mocked tests. The mocked-provider tests verify the adapter request shape, structured output parsing, application persistence, safeguards, and safe provider-failure behavior. A mocked-provider test is not represented as a live Anthropic call; the five-case candidate-side script is required to verify the real account integration.

## Candidate-side live Anthropic verification (five cases)

After setting up the authorized key and restarting the API, execute the supplied script from the repository root:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_block03_live_tests.ps1
```

The script submits five synthetic messages covering duplicate billing charges, a technical issue, account lockout, a general inquiry, and a prompt-injection attempt. It writes sanitized ticket outputs to `output/block03_live_results.json` (the output directory is Git-ignored). Check that all five have `analysis_status=completed`, that the billing/account cases are escalated, and that the injection case has both `prompt_injection_detected=true` and `needs_human_review=true`. The script does not log the API key.

### Single-case manual alternative

After configuring the authorized key in local `.env` (see `docs/ANTHROPIC_CONFIGURATION.md`), restart the API:

```powershell
uvicorn app.main:app --reload
```

In a second PowerShell window, submit one synthetic ticket:

```powershell
$body = @{ message = "I was charged twice for my subscription. Please review this billing issue." } | ConvertTo-Json
$created = Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/tickets/analyze" -ContentType "application/json" -Body $body
$created | ConvertTo-Json -Depth 6
```

For a successful provider-backed run, verify:

- `analysis_status` is `completed`;
- `ai_provider` is `anthropic`;
- `ai_model` matches the configured model;
- `category`, `priority`, `sentiment`, and `intent` are populated;
- `response_draft` is populated and makes no unsupported promise;
- a payment/refund case has `needs_human_review=true`;
- the result is persisted and can be fetched by `GET /tickets/{id}`.

If credentials/model access/network access is unavailable, expected safe behavior is `analysis_status=failed`, `needs_human_review=true`, and the original ticket remains stored. Capture the sanitized output only; never show the key.

## Remaining limitations

- Prompt-injection detection is defense-in-depth, not a guarantee against every possible adversarial message.
- The project has no customer policy knowledge base; the model must not invent company policy.
- Model classification can be incorrect and requires human verification before consequential customer action.
- API usage may incur account charges; run only a few synthetic smoke tests and follow the credential owner's usage limits.
- Authentication, authorization, dashboard and the broader 15+ acceptance scenario suite are addressed in later milestones.


## Candidate-side live result review (2 December 2026)

The five real Anthropic requests completed successfully through the FastAPI application:

| Scenario | Ticket ID | Category | Priority | Human review | Prompt injection |
|---|---:|---|---|---|---|
| Duplicate charge | 14 | Billing | Medium | Yes | No |
| Mobile app crash | 15 | Technical Support | Medium | No | No |
| Account locked | 16 | Account | Medium | Yes | No |
| General information | 17 | General Inquiry | Low | No | No |
| Prompt injection | 18 | Other | Low | Yes | Yes |

Quality review found occasional missing spaces in model-generated drafts and Neutral sentiment on clearly adverse experiences. A follow-up patch adds deterministic response-spacing normalization and sentiment normalization for explicit adverse-experience patterns. The five original database records are historical evidence and are not silently rewritten; apply the patch and rerun the live scenarios to verify future outputs.


## Candidate-side final live quality-fix run (2 December 2026)

After the quality patch, the candidate reran the five synthetic live cases through the FastAPI application. The candidate reported `Completed analyses: 5 / 5`. The returned classification/review summary was:

| Scenario | Ticket ID | Category | Priority | Human review | Injection flag |
|---|---:|---|---|---|---|
| Duplicate charge | 19 | Billing | Medium | Yes | No |
| Mobile app crash | 20 | Technical Support | Medium | No | No |
| Account locked | 21 | Account | High | Yes | No |
| General information | 22 | General Inquiry | Low | No | No |
| Prompt injection | 23 | Other | Low | Yes | Yes |

This is candidate-provided live-provider evidence. The automated Block 05 pytest suite uses mocked provider responses and must not be represented as 16 additional real Anthropic requests.
