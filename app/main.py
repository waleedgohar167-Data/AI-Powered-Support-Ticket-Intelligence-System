"""FastAPI application factory and application entry point."""

from contextlib import asynccontextmanager
import logging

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
        version="0.3.0",
        description=(
            "Support ticket intake, Anthropic-powered classification, safe response "
            "drafting, structured output validation, and human-review escalation."
        ),
        lifespan=lifespan,
    )
    application.state.engine = database_engine
    application.state.session_factory = session_factory
    application.include_router(health_router)
    application.include_router(tickets_router)
    return application


app = create_app()
