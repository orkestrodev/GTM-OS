-- Isolated NOSUPERUSER roles and databases for TwentyCRM, Cal.com, and n8n

CREATE ROLE twenty_user WITH LOGIN PASSWORD 'replace_with_twenty_db_password' NOSUPERUSER NOCREATEDB NOCREATEROLE CONNECTION LIMIT 25;
CREATE ROLE calcom_user WITH LOGIN PASSWORD 'replace_with_calcom_db_password' NOSUPERUSER NOCREATEDB NOCREATEROLE CONNECTION LIMIT 25;
CREATE ROLE n8n_user WITH LOGIN PASSWORD 'replace_with_n8n_db_password' NOSUPERUSER NOCREATEDB NOCREATEROLE CONNECTION LIMIT 20;

CREATE DATABASE twenty_db OWNER twenty_user;
CREATE DATABASE calcom_db OWNER calcom_user;
CREATE DATABASE n8n_db OWNER n8n_user;

REVOKE ALL ON DATABASE twenty_db FROM PUBLIC;
REVOKE ALL ON DATABASE calcom_db FROM PUBLIC;
REVOKE ALL ON DATABASE n8n_db FROM PUBLIC;

\connect n8n_db

CREATE TABLE IF NOT EXISTS dead_letter_events (
    id BIGSERIAL PRIMARY KEY,
    received_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    workflow_name TEXT NOT NULL,
    node_name TEXT,
    http_status INT,
    error_message TEXT,
    raw_payload JSONB NOT NULL,
    replayed_at TIMESTAMPTZ
);

CREATE INDEX IF NOT EXISTS idx_dead_letter_received_at ON dead_letter_events (received_at);

CREATE TABLE IF NOT EXISTS webhook_dedup_events (
    event_id TEXT PRIMARY KEY,
    source TEXT NOT NULL,
    processed_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_webhook_dedup_processed_at ON webhook_dedup_events (processed_at);

GRANT ALL PRIVILEGES ON TABLE dead_letter_events, webhook_dedup_events TO n8n_user;
GRANT USAGE, SELECT ON SEQUENCE dead_letter_events_id_seq TO n8n_user;
