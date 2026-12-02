# Final Submission Checklist

Use this list on the candidate's Windows machine before the final 6:00 PM handover.

## Repository and code

- [ ] Latest source and documentation are committed to `main`.
- [ ] `git push origin main` completes successfully.
- [ ] `git status -sb` shows `main...origin/main` with no uncommitted files.
- [ ] `.env` is ignored and not tracked.
- [ ] No API keys, passwords, real customer data or database files are staged.
- [ ] README setup and run commands work from a clean terminal.

## Application

- [ ] Dependencies install in `.venv`.
- [ ] `python -m pytest -v` passes.
- [ ] `GET /health` returns a healthy response.
- [ ] Dashboard loads at `/` in a local browser.
- [ ] Ticket list and ticket detail load.
- [ ] AI result, response draft and human-review state are visible.
- [ ] Prompt-injection case shows its detection/review state.
- [ ] Response drafts are not sent automatically.

## Documentation and evidence

- [ ] README and architecture explanation are present.
- [ ] Database schema and API specification are present.
- [ ] QA report and pass/fail evidence are present.
- [ ] Known limitations and improvement recommendations are documented.
- [ ] Capture actual dashboard screenshots under `docs/evidence/`.
- [ ] Prepare to give a concise live demonstration and technical explanation.

## Final handover

- [ ] GitHub repository URL is ready to share.
- [ ] Local run instructions are ready.
- [ ] Final commit hash is recorded.
- [ ] Final application is running and ready for technical review.
- [ ] Submission email includes repository URL, commit, test summary, demo/evidence references and known limitations.

**Evidence honesty:** Do not mark a screenshot, screen recording, live browser check, final GitHub push or final demo as complete until it has actually been performed on the candidate's machine.
