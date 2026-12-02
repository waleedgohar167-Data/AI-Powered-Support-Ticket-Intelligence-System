# Repository Structure — Final Project

The repository contains the complete Blocks 01–05 implementation, with finalization and submission documentation added in Block 06/07.

```text
AI-Powered-Support-Ticket-Intelligence-System/
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI app factory, dashboard and router registration
│   ├── api/routes/
│   │   ├── health.py            # GET /health
│   │   └── tickets.py           # Ticket intake, analysis, list and detail routes
│   ├── core/config.py           # Environment-backed settings and secret handling
│   ├── db/
│   │   ├── base.py               # SQLAlchemy declarative base
│   │   ├── database.py           # Engine, sessions and request dependency
│   │   ├── migrations.py         # Forward-only schema upgrade
│   │   └── models.py              # Ticket ORM model
│   ├── schemas/
│   │   ├── ticket.py              # API request/response contracts and enums
│   │   └── ai.py                  # Validated structured AI output contract
│   ├── services/
│   │   ├── ai_service.py          # Anthropic adapter, output parsing and safety controls
│   │   └── ticket_service.py      # Ticket persistence and analysis updates
│   └── static/
│       ├── index.html             # Dashboard application shell
│       ├── dashboard.css          # Responsive dashboard styling
│       └── dashboard.js           # Same-origin API integration and interactions
├── docs/
│   ├── evidence/                  # Candidate-captured screenshots (add before final submission)
│   ├── API_SPECIFICATION.md
│   ├── ANTHROPIC_CONFIGURATION.md
│   ├── BLOCK_01_SUBMISSION_NOTE.md
│   ├── BLOCK_02_EVIDENCE.md
│   ├── BLOCK_03_EVIDENCE.md
│   ├── BLOCK_04_EVIDENCE.md
│   ├── BLOCK_05_EVIDENCE.md
│   ├── BLOCK_05_TEST_REPORT.md
│   ├── BLOCK_06_FINALIZATION.md
│   ├── BLOCK_07_FINAL_SUBMISSION.md
│   ├── DEMO_GUIDE.md
│   ├── FINAL_SUBMISSION_CHECKLIST.md
│   ├── FINAL_SUBMISSION_EMAIL.md
│   ├── REPOSITORY_STRUCTURE.md
│   ├── STRUCTURED_OUTPUT_EXAMPLES.md
│   ├── TECHNICAL_BLUEPRINT.md
│   └── database_schema.sql
├── scripts/
│   ├── run_block03_live_tests.ps1  # Five real Anthropic-backed synthetic checks
│   ├── run_block05_qa.ps1          # Full automated QA/regression runner
│   └── verify_final_submission.ps1 # Final local verification and secret checks
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   ├── test_ai_pipeline.py
│   ├── test_block05_qa.py
│   ├── test_dashboard.py
│   └── test_migrations.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Separation of concerns

- `api/routes` owns HTTP behavior and status codes.
- `schemas` defines strict request, response and AI output contracts.
- `services` owns classification orchestration, deterministic safeguards and persistence workflows.
- `db` owns engine/session creation, ORM mapping and the additive schema migration.
- `static` is the same-origin dashboard; it calls the FastAPI API rather than maintaining a separate data store.
- `tests` verifies API, database, AI logic, safety behavior, dashboard integration and QA cases.
- `docs` records architecture, endpoint contracts, test evidence, known limitations and final delivery instructions.

Local secrets, SQLite files, virtual environments, caches and generated QA output are excluded through `.gitignore`.
