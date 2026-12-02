"""FastAPI application factory and application entry point."""

from contextlib import asynccontextmanager
import logging
from pathlib import Path

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from fastapi import FastAPI
from sqlalchemy.engine import Engine

from app.api.routes.health import router as health_router
from app.api.routes.tickets import router as tickets_router
from app.core.config import get_settings
from app.db.base import Base
from app.db.database import build_engine, build_session_factory
from app.db.migrations import upgrade_schema
from app.db import models  # noqa: F401 - register ORM models with Base.metadata

logger = logging.getLogger(__name__)
STATIC_DIR = Path(__file__).resolve().parent / "static"


def create_app(engine: Engine | None = None) -> FastAPI:
    """Create the API application; injectable engines make tests isolated."""
    settings = get_settings()
    database_engine = engine or build_engine(settings.database_url)
    session_factory = build_session_factory(database_engine)

    @asynccontextmanager
    async def lifespan(application: FastAPI):
        try:
            Base.metadata.create_all(bind=database_engine)
            upgrade_schema(database_engine)
        except Exception as exc:  # allow /health to report startup DB failure
            logger.exception("Database schema initialization failed (%s).", type(exc).__name__)
        yield
        database_engine.dispose()

    application = FastAPI(
        title=settings.app_name,
        version="0.4.0",
        description=(
            "Support ticket intake, Anthropic-powered classification, safe response "
            "drafting, structured output validation, human-review escalation, and a live operations dashboard."
        ),
        lifespan=lifespan,
    )
    application.state.engine = database_engine
    application.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @application.get("/", include_in_schema=False, summary="Serve the ticket dashboard")
    def dashboard() -> FileResponse:
        return FileResponse(STATIC_DIR / "index.html")

    application.state.session_factory = session_factory
    application.include_router(health_router)
    application.include_router(tickets_router)
    return application


app = create_app()
