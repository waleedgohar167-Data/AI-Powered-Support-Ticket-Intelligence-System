"""Small forward-only schema upgrades for this SQLite-first assessment project."""

from sqlalchemy import inspect, text
from sqlalchemy.engine import Engine


def upgrade_schema(engine: Engine) -> None:
    """Add columns introduced after Block 02 without deleting existing tickets."""
    inspector = inspect(engine)
    if "tickets" not in inspector.get_table_names():
        return

    existing_columns = {column["name"] for column in inspector.get_columns("tickets")}
    if "prompt_injection_detected" not in existing_columns:
        # BOOLEAN with a non-null false default is accepted by SQLite and PostgreSQL.
        with engine.begin() as connection:
            connection.execute(
                text(
                    "ALTER TABLE tickets ADD COLUMN "
                    "prompt_injection_detected BOOLEAN NOT NULL DEFAULT FALSE"
                )
            )
