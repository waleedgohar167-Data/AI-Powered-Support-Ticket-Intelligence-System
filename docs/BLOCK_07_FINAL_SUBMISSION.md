# Block 07 — Final Demonstration & Submission

**Project:** AI-Powered Support Ticket Intelligence System  
**Milestone:** Block 07 — Final Demonstration & Submission  
**Final deadline stated in the assignment:** 6:00 PM

## Assignment deliverables and evidence map

| Required final deliverable | Where it is provided | Candidate final check |
|---|---|---|
| GitHub repository URL | `https://github.com/waleedgohar167-Data/AI-Powered-Support-Ticket-Intelligence-System` | Confirm latest `main` commit is pushed and clean |
| Working application / local run instructions | Root `README.md` | Start the server and open the dashboard |
| README and architecture explanation | `README.md`, `docs/TECHNICAL_BLUEPRINT.md`, `docs/architecture.mmd` | Confirm files are present and current |
| Database schema | `docs/database_schema.sql`, `docs/TECHNICAL_BLUEPRINT.md` | Confirm schema docs match the current application model |
| API test evidence | `docs/BLOCK_02_EVIDENCE.md`, `docs/API_SPECIFICATION.md`, QA report | Keep latest Windows test output in local `output` folder; report summary in QA docs |
| AI test results | `docs/BLOCK_03_EVIDENCE.md`, `docs/STRUCTURED_OUTPUT_EXAMPLES.md` | Confirm five live synthetic cases and retain sanitized output locally if desired |
| Screenshots/demo | `docs/evidence/` and `docs/DEMO_GUIDE.md` | Candidate must capture real local browser screenshots or demonstrate live |
| Known limitations | `docs/BLOCK_06_FINALIZATION.md`, root README | Review and be ready to explain |

The assignment explicitly requires a concise live demonstration and technical explanation. It asks for screenshots/demo evidence, but does not explicitly require a recorded video. Block 04 permits screenshots or a screen recording. Follow any additional instruction management may provide separately.

## Start the complete application

Open PowerShell in the repository root:

```powershell
cd "E:\AI-Powered-Support-Ticket-Intelligence-System"
.\.venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --host 127.0.0.1 --port 8003
```

If port 8003 is already in use, choose another available port, for example 8004, and use that same port throughout the demo.

Open:

- Dashboard: `http://127.0.0.1:8003/`
- Swagger UI: `http://127.0.0.1:8003/docs`
- Health endpoint: `http://127.0.0.1:8003/health`

## Final demo flow

Use synthetic ticket text only. A new-ticket action calls the live Anthropic provider and may consume API credits. Prefer inspecting the tickets already created during earlier milestones; create another ticket only if needed for demonstration.

1. **Application startup:** Show the Uvicorn startup message and open the dashboard.
2. **Service health:** Show the dashboard's health indicator and/or `/health` response.
3. **Dashboard overview:** Explain total tickets, completed analysis count, high/critical workload and human-review count.
4. **Category and priority view:** Explain the category and priority breakdowns.
5. **Ticket investigation:** Search for a billing or account ticket and open its detail view. Explain category, priority, sentiment, intent and response draft.
6. **Human-review case:** Open the locked-account or duplicate-charge case and explain why it was escalated.
7. **Prompt-injection case:** Open the prompt-injection record and show the detection flag and human-review requirement. Do not attempt to reveal or display hidden prompts or secrets.
8. **Draft safety:** Show that the response is a draft, can be copied for agent review, and is not automatically sent to a customer.
9. **Architecture/testing explanation:** Briefly explain FastAPI, Pydantic, SQLite/SQLAlchemy, the Anthropic adapter, the dashboard and the 67-test QA suite.
10. **Limitations:** State that authentication/roles and a company policy knowledge base are not implemented, and that human review is required before consequential customer actions.

## Suggested screenshot set

Capture screenshots from the actual running Windows browser. Do not use mockups or generated images as evidence of application execution.

- `docs/evidence/01-dashboard-overview.png` — overview metrics and category/priority breakdown.
- `docs/evidence/02-ticket-list-filters.png` — ticket list with a visible filter/search state.
- `docs/evidence/03-ticket-detail.png` — selected ticket with classification and response draft.
- `docs/evidence/04-human-review.png` — payment/account case showing review reason.
- `docs/evidence/05-prompt-injection.png` — injection flag and mandatory review.
- Optional `docs/evidence/06-api-docs.png` — Swagger endpoint view or health response.

Use `Win + Shift + S` to capture a screenshot. Save the image using the exact filename listed above. Ensure the screenshot does not expose `.env`, API keys, passwords, one-time codes, browser credential managers or real customer personal data.

## Final verification and GitHub publication

Run the final verification script:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\verify_final_submission.ps1
```

Review exactly which files will be staged, then commit and push:

```powershell
git status -sb
git add .
git diff --cached --check
git diff --cached --name-only
git commit -m "docs: finalize project documentation and submission package"
git push origin main
git status -sb
git log -1 --oneline
```

Do not proceed if `.env`, database files, `.venv`, or secrets appear in the staged file list. If a credential was ever committed, rotate it and clean Git history as appropriate; `.gitignore` alone does not erase prior commits.

## Final technical handover points

Be prepared to explain:

- Why tickets are persisted before the provider call.
- Why provider failure retains the ticket and requires manual review.
- How Pydantic validates the LLM's structured JSON.
- Which deterministic safeguards force escalation.
- Why a response draft is not sent automatically.
- What the 67 automated tests cover and which AI tests are mocked versus live.
- Why the current dashboard limit is 100 records and why authentication is a production requirement.

## Candidate completion record

Complete this section after the final local run and GitHub push:

- Final verification output: `output/final_verification.txt`
- Final commit: record the short hash after pushing.
- Screenshot files: place the captured images under `docs/evidence/`.
- Live demo: demonstrate the locally running application during the technical review.

Do not describe screenshots, video, final pushes or live checks as completed until they have actually been performed in the candidate's Windows environment.

## Previously published milestone commits

The candidate's earlier milestone pushes were reported as:

| Milestone | Commit | Commit message |
|---|---|---|
| Block 01 | `f853e17` | `docs: complete block 01 technical blueprint` |
| Block 02 | `34f1ddc` | `feat: implement block 02 backend and database` |
| Block 03 | `f75ac6c` | `feat: integrate anthropic AI ticket intelligence` |
| Block 04 | `50b2912` | `feat: implement support ticket intelligence dashboard` |
| Block 05 | `3b9ec05` | `test: complete block 05 quality assurance` |

These are historical milestones. Record the new finalization commit hash after the final Block 06/07 push.
