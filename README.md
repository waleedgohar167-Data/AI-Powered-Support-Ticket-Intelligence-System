# AI-Powered Support Ticket Intelligence System

**Project 01 | Block 01: Technical Planning & Architecture**

A support-ticket intelligence application that accepts customer messages, classifies category, priority, sentiment and intent, drafts a professional response, and flags cases that need human review.

## Selected implementation

- **Backend/API:** Python 3.11+ and FastAPI
- **Validation:** Pydantic v2
- **Persistence:** SQLite with SQLAlchemy 2.x
- **AI integration:** Provider adapter for an approved LLM API (OpenAI adapter planned for Block 03)
- **Dashboard:** Responsive HTML, CSS and vanilla JavaScript served by FastAPI
- **Testing:** pytest and FastAPI TestClient

The stack is intentionally lightweight so the complete application can be built, tested and demonstrated inside the six-hour execution window. SQLite avoids a separate database service while retaining persistent storage. The provider adapter keeps the intelligence layer replaceable.

## Project structure

```text
AI-Powered-Support-Ticket-Intelligence-System/
├── app/
│   ├── api/routes/          # HTTP endpoints
│   ├── core/                # settings and shared configuration
│   ├── db/                  # database connection and ORM models
│   ├── schemas/             # Pydantic request/response contracts
│   ├── services/            # ticket workflow, AI provider, safeguards
│   ├── static/              # dashboard assets
│   └── main.py              # FastAPI application entry point
├── docs/                    # architecture, schema, API and milestone evidence
├── tests/                   # automated tests
├── .env.example             # configuration template; no real secrets
├── .gitignore
└── requirements.txt
```

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

The application implementation is delivered in the following milestones. After Block 02, run it with:

```powershell
uvicorn app.main:app --reload
```

API documentation will be available at `http://127.0.0.1:8000/docs` when the backend is implemented.

## Configuration and secrets

Set the approved provider and model in `.env`. Keep real API keys only in the local `.env` file. Never commit `.env` or paste secrets into source code, screenshots, logs, or GitHub.

## Milestone delivery

| Block | Deadline | Outcome |
|---|---:|---|
| 01 | 12:30 PM | Architecture, stack rationale, database schema, API contract, repository skeleton |
| 02 | 2:00 PM | FastAPI backend, validation, SQLite persistence, endpoint evidence |
| 03 | 3:15 PM | AI classification, response generation, safeguards, five test cases |
| 04 | 4:15 PM | Integrated ticket dashboard |
| 05 | 5:00 PM | 15+ scenario test report and fixes |
| 06 | 5:30 PM | Clean codebase and complete technical documentation |
| 07 | 6:00 PM | Final demo and project submission |

See `docs/TECHNICAL_BLUEPRINT.md` for the detailed design and `docs/API_SPECIFICATION.md` for the endpoint contract.
