# Block 01 Submission Note

**Project:** AI-Powered Support Ticket Intelligence System  
**Candidate:** Waleed Khan  
**Milestone:** Block 01 — Technical Planning & Architecture  
**Scheduled submission:** 12:30 PM

## Deliverables included

1. Architecture diagram and component interaction flow: `TECHNICAL_BLUEPRINT.md`
2. Technology stack and rationale: `TECHNICAL_BLUEPRINT.md`
3. Database schema: `database_schema.sql` and the data dictionary in `TECHNICAL_BLUEPRINT.md`
4. API specifications: `API_SPECIFICATION.md`
5. Initial repository structure: `REPOSITORY_STRUCTURE.md`
6. Project setup, configuration template and ignore rules: root-level project files

## Design decisions

The project uses FastAPI, Pydantic, SQLAlchemy and SQLite, with a lightweight browser dashboard. An LLM provider adapter isolates model-specific integration. AI outputs are validated before they are accepted, and uncertain or sensitive requests are flagged for human review. Customer responses remain drafts and are not automatically sent.

## Block 02 implementation sequence

1. Add environment-based settings and database session management.
2. Implement the SQLAlchemy ticket model and create the SQLite table.
3. Implement Pydantic request, response and enum schemas.
4. Implement `GET /health`, `POST /tickets/analyze`, `GET /tickets` and `GET /tickets/{id}`.
5. Add API tests and capture successful request/response evidence.

**Repository status:** Published to the candidate's GitHub repository. Block 01 commit: `f853e17` (`docs: complete block 01 technical blueprint`). Local `main` was confirmed synchronized with `origin/main` at submission time.
