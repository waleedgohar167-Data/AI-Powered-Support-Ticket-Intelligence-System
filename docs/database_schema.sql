-- Block 03 persistent schema.
-- AI-derived fields remain nullable for failed/pending analyses.
-- prompt_injection_detected records the deterministic/model safety flag.

CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_ref VARCHAR(36) NOT NULL UNIQUE,
    message TEXT NOT NULL,
    analysis_status VARCHAR(20) NOT NULL DEFAULT 'pending',
    category VARCHAR(40) NULL,
    priority VARCHAR(20) NULL,
    sentiment VARCHAR(20) NULL,
    intent VARCHAR(120) NULL,
    response_draft TEXT NULL,
    needs_human_review BOOLEAN NULL,
    review_reason TEXT NULL,
    prompt_injection_detected BOOLEAN NOT NULL DEFAULT FALSE,
    ai_provider VARCHAR(40) NULL,
    ai_model VARCHAR(100) NULL,
    created_at DATETIME NOT NULL
);

CREATE INDEX IF NOT EXISTS ix_tickets_created_at ON tickets (created_at);
CREATE INDEX IF NOT EXISTS ix_tickets_priority ON tickets (priority);
CREATE INDEX IF NOT EXISTS ix_tickets_category ON tickets (category);
CREATE INDEX IF NOT EXISTS ix_tickets_needs_human_review ON tickets (needs_human_review);
CREATE INDEX IF NOT EXISTS ix_tickets_analysis_status ON tickets (analysis_status);
