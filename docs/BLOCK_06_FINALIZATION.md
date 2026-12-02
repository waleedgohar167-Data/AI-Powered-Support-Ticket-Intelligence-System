# Block 06 — Finalization & Documentation

**Project:** AI-Powered Support Ticket Intelligence System  
**Milestone:** Block 06 — Finalization & Documentation  
**Purpose:** Prepare the repository so another developer can understand, configure, run, test and review the application independently.

## Finalization work

### Codebase and repository organization

- Organized the application into API routes, settings, database, schemas, services and static dashboard assets.
- Kept automated tests separate from application code.
- Added a repository structure reference and refreshed the root README to describe the completed project rather than the earlier Block 02-only state.
- Documented the run commands, API routes, testing workflow, provider configuration, demo steps and limitations.
- Kept local databases, virtual environments, generated output and secrets out of source control through `.gitignore`.

### Environment and secret handling

The application uses environment-backed settings. The `.env.example` file is a template and contains an empty API-key value. The actual Anthropic credential belongs only in the developer's local `.env` file or approved environment variables.

Candidate-side security checks previously recorded:

- `git check-ignore -v .env` identified the `.env` ignore rule.
- `git ls-files -- .env` returned no tracked `.env` file.
- A scan of changed project files found no Anthropic key prefix.

These checks describe the candidate's local repository at the time of verification. Before every final push, rerun the checks in `scripts/verify_final_submission.ps1` and review the staged file list. If a secret was ever committed, rotate/revoke it; adding `.env` to `.gitignore` does not remove a secret from Git history.

### Database and existing data

- SQLite is the default local database and is created by the application when needed.
- The Block 03 schema upgrade adds the prompt-injection flag without dropping existing ticket data.
- Do not delete `support_tickets.db` during finalization; it contains the candidate's local ticket evidence.
- The database is Git-ignored and is not included in the source archive.
- Back up the local database separately if its ticket history must be retained after the assessment.

### Automated verification

Candidate-side Windows execution on Python 3.13.5 recorded:

```text
67 passed in 4.90s
```

The dedicated QA script also ran the same complete suite and recorded:

```text
67 passed in 12.55s
QA suite passed. Output saved to output\block05_pytest_results.txt
```

The development package was independently rerun during finalization and also completed:

```text
67 passed
```

Automated AI tests use deterministic mocked provider responses and isolated test databases. They do not make live Anthropic calls or consume API credits. The five real Anthropic-backed cases were completed separately during Block 03 and are documented in `docs/BLOCK_03_EVIDENCE.md`.

### Dependency and runtime setup

- Python 3.11+ is specified; candidate's Windows environment is Python 3.13.5.
- Dependencies are pinned by compatible version ranges in `requirements.txt`.
- The frontend is served by FastAPI and does not require Node.js or a separate build step.
- The default documented local port is 8003. Choose another free port if occupied.

## Final local verification

From the repository root in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\verify_final_submission.ps1
```

The script runs the full pytest suite, verifies the local secret-file ignore/tracking state without printing secret contents, and checks that the final documentation files exist. The verbose test report is written under the Git-ignored `output` directory.

## Known limitations

1. **Authentication and authorization:** The application has no user login, roles or access-control layer. Do not expose it to the public internet or use it as a production multi-user service.
2. **No company policy knowledge base:** The AI cannot determine actual refund eligibility, contractual policy or account state. It must not invent policy or claim it has taken an action.
3. **Human review:** Model classification can be wrong or inconsistent. Payment disputes, account-security events, critical issues, prompt-injection signals and uncertain cases must be reviewed by a human before consequential action.
4. **Provider dependence and cost:** Live AI analysis requires a valid Anthropic API credential, network access, model availability and account usage. Real API calls may incur charges.
5. **Data handling:** A live Anthropic request sends the ticket message to the provider. Use synthetic data for the assessment. Obtain management approval and follow applicable data-handling rules before using real customer information.
6. **Prompt-injection defense:** Pattern detection and instructions are defense-in-depth, not a guarantee that every adversarial input will be detected.
7. **Response drafts:** Draft text may need editing. The system does not send the draft to customers.
8. **Dashboard volume:** The dashboard loads at most 100 tickets per request. Add server-side pagination and aggregate endpoints for larger workloads.
9. **SQLite scope:** SQLite is suitable for a local assessment/demo. A concurrent production service should use a managed database, backup/restore procedures and monitoring.
10. **Operational observability:** Production metrics, distributed tracing, centralized audit logs and alerting are not implemented.

## Recommended future improvements

- Add authenticated users, role-based permissions and audit trails.
- Add a reviewed company knowledge base with retrieval and source citations for policy-grounded responses.
- Introduce server-side pagination and database-level dashboard aggregates.
- Add explicit retention/deletion policy, database backup/restore automation and migration versioning.
- Add provider rate-limit handling, retry policy with idempotency, request correlation and usage/cost monitoring.
- Add broader adversarial evaluation and human-reviewed quality labels for classification and response drafts.
- Deploy behind HTTPS and a secure reverse proxy only after completing authentication, authorization and operational hardening.

## Block 06 completion statement

The repository now includes the application setup guide, environment template, architecture/API/database references, testing instructions, security guidance, known limitations and future improvement recommendations. Candidate-side final checks and GitHub push must be performed from the Windows working copy before submission.
