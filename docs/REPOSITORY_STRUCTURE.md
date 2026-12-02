# Repository Structure

The initial Block 01 skeleton has been expanded through Block 03 into a working API, Anthropic intelligence layer and safety checks. The dashboard remains planned for Block 04.

```text
AI-Powered-Support-Ticket-Intelligence-System/
├── app/
│   ├── __init__.py
│   ├── main.py                  # FastAPI app factory and entry point
│   ├── api/
│   │   └── routes/
│   │       ├── health.py        # GET /health
│   │       └── tickets.py       # POST /tickets/analyze, GET ticket routes
│   ├── core/
│   │   └── config.py            # Environment-based application settings
│   ├── db/
│   │   ├── base.py              # SQLAlchemy declarative base
│   │   ├── database.py          # Engine, sessions and request dependency
│   │   ├── migrations.py        # Forward-only schema upgrades
│   │   └── models.py            # Ticket ORM model
│   ├── schemas/
│   │   ├── ticket.py            # Pydantic request/response models and enums
│   │   └── ai.py                # Validated structured AI output model
│   ├── services/
│   │   ├── ai_service.py        # Anthropic adapter, output and safety validation
│   │   └── ticket_service.py    # Ticket persistence and analysis results
│   └── static/                  # Dashboard assets (Block 04)
├── docs/
│   ├── API_SPECIFICATION.md
│   ├── BLOCK_01_SUBMISSION_NOTE.md
│   ├── BLOCK_02_EVIDENCE.md
│   ├── BLOCK_03_EVIDENCE.md
│   ├── STRUCTURED_OUTPUT_EXAMPLES.md
│   ├── ANTHROPIC_CONFIGURATION.md
│   ├── database_schema.sql
│   ├── REPOSITORY_STRUCTURE.md
│   └── TECHNICAL_BLUEPRINT.md
├── scripts/
│   └── run_block03_live_tests.ps1 # Five synthetic live provider checks
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   ├── test_ai_pipeline.py
│   └── test_migrations.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

The separation keeps HTTP routing, validation, AI-provider communication, safety controls and persistence independently testable. Block 04 will add the live dashboard assets.

## Block 04 additions

```text
app/static/
├── index.html          # Dashboard application shell and ticket-intake dialog
├── dashboard.css       # Responsive dashboard layout and visual states
└── dashboard.js        # Same-origin API integration, rendering, search and filters

tests/test_dashboard.py # Dashboard route, static assets and API wiring checks
docs/BLOCK_04_EVIDENCE.md # Frontend integration and verification evidence
```


## Block 05 additions

- `tests/test_block05_qa.py` — 16 ticket scenario cases plus invalid input, provider outage, API storage failure, and database failure checks.
- `scripts/run_block05_qa.ps1` — full QA/regression runner; saves verbose output under `output/`.
- `docs/BLOCK_05_TEST_REPORT.md` — scenario matrix, pass/fail expectations, failure-handling matrix, limitations.
- `docs/BLOCK_05_EVIDENCE.md` — concise milestone evidence and execution commands.
