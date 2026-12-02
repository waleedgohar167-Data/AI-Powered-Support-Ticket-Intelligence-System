-- Initial relational schema for Block 01.
-- SQLAlchemy models in Block 02 will implement this design.

CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_ref VARCHAR(36) NOT NULL UNIQUE,
    message TEXT NOT NULL,
    category VARCHAR(40) NOT NULL,
    priority VARCHAR(20) NOT NULL,
    sentiment VARCHAR(20) NOT NULL,
    intent VARCHAR(120) NOT NULL,
    response_draft TEXT NOT NULL,
    needs_human_review BOOLEAN NOT NULL DEFAULT 0,
    review_reason TEXT NULL,
    ai_provider VARCHAR(40) NULL,
    ai_model VARCHAR(100) NULL,
    created_at DATETIME NOT NULL
);

CREATE INDEX IF NOT EXISTS ix_tickets_created_at ON tickets (created_at);
CREATE INDEX IF NOT EXISTS ix_tickets_priority ON tickets (priority);
CREATE INDEX IF NOT EXISTS ix_tickets_category ON tickets (category);
CREATE INDEX IF NOT EXISTS ix_tickets_needs_human_review ON tickets (needs_human_review);
