# Repository Structure

The initial Block 01 skeleton has been expanded in Block 02 into the following working backend structure. The later AI and dashboard modules remain planned for their respective milestones.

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
│   │   └── models.py            # Ticket ORM model
│   ├── schemas/
│   │   └── ticket.py            # Pydantic request/response models and enums
│   ├── services/
│   │   └── ticket_service.py    # Ticket persistence operations
│   └── static/                  # Dashboard assets (Block 04)
├── docs/
│   ├── API_SPECIFICATION.md
│   ├── BLOCK_01_SUBMISSION_NOTE.md
│   ├── BLOCK_02_EVIDENCE.md
│   ├── database_schema.sql
│   ├── REPOSITORY_STRUCTURE.md
│   └── TECHNICAL_BLUEPRINT.md
├── tests/
│   ├── conftest.py
│   └── test_api.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

The separation keeps HTTP routing, validation, persistence and business workflows independently testable. Block 03 will add the AI provider and safety modules; Block 04 will add the live dashboard assets.
