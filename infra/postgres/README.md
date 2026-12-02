# `infra/postgres`

## Overview
PostgreSQL 16 initialization and database isolation configuration for `twenty_db`, `calcom_db`, and `n8n_db`.

## Subdirectories & Boundaries
- `init`: [./init/README.md](./init/README.md) - Isolated `NOSUPERUSER` roles, database creation, and `n8n_db` operational tables (`dead_letter_events`, `webhook_dedup_events`).
