# `infra/postgres/init`

## Overview
PostgreSQL 16 bootstrap SQL scripts executed on first container initialization.

## Interface
- `01_init_databases.sql:twenty_user`, `calcom_user`, `n8n_user` (isolated `NOSUPERUSER` roles)
- `01_init_databases.sql:twenty_db`, `calcom_db`, `n8n_db` (isolated databases)
- `01_init_databases.sql:dead_letter_events`, `webhook_dedup_events` (operational tables in `n8n_db`)

## Invariants
- All three application roles MUST be `NOSUPERUSER NOCREATEDB NOCREATEROLE` with explicit `CONNECTION LIMIT` (`01_init_databases.sql`).
- `REVOKE ALL ON DATABASE ... FROM PUBLIC` MUST be enforced for all three databases (`01_init_databases.sql`).

## Side Effects
- Creates roles, databases, tables, indexes, and grants in PostgreSQL 16 on initial volume boot.

## Verification
- Run: `docker compose -f infra/docker-compose.yml --profile automation config --quiet`
