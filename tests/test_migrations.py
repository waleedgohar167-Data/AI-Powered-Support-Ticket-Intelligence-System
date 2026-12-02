"""Forward-only database migration tests."""

from sqlalchemy import create_engine, inspect, text

from app.db.migrations import upgrade_schema


def test_block03_migration_adds_prompt_injection_flag_without_dropping_ticket_table():
    engine = create_engine("sqlite://")
    try:
        with engine.begin() as connection:
            connection.execute(
                text(
                    "CREATE TABLE tickets (id INTEGER PRIMARY KEY, message TEXT NOT NULL)"
                )
            )
            connection.execute(
                text("INSERT INTO tickets (id, message) VALUES (1, 'existing ticket')")
            )

        upgrade_schema(engine)

        columns = {column["name"] for column in inspect(engine).get_columns("tickets")}
        assert "prompt_injection_detected" in columns
        with engine.connect() as connection:
            row = connection.execute(
                text("SELECT id, message, prompt_injection_detected FROM tickets WHERE id=1")
            ).one()
        assert row.id == 1
        assert row.message == "existing ticket"
        assert row.prompt_injection_detected in (False, 0)
    finally:
        engine.dispose()
