# `infra/scripts`

## Overview
Host-level operational bash scripts for encrypted nightly backups, monthly restore drills, 15-minute container/disk/OOM watchdogs, and nightly n8n workflow Git-sync checks.

## Interface
- `backup_nightly.sh` (03:00 UTC `pg_dump -Fc` + `age` encryption + S3 upload + `HEALTHCHECKS_BACKUP_URL` ping)
- `verify_restore.sh` (monthly throwaway `postgres:16.4-alpine` restore drill querying `core.workspace` and `dead_letter_events`)
- `host_watchdog.sh` (15-min check for disk `>80%`, kernel OOMs, and exited/restarting containers -> Telegram)
- `export_n8n_workflows.sh` (nightly `n8n export:workflow --all` diff against `workflows/n8n/` -> Telegram)

## Invariants
- `backup_nightly.sh` MUST fail if any dump is `<= 51200` bytes (`50 KB`) and MUST ping `HEALTHCHECKS_BACKUP_URL` only on zero-exit success.
- `verify_restore.sh` MUST clean up its throwaway container and temp directory via `trap`.

## Side Effects
- Reads `infra/.env`, runs `docker compose` / `docker` commands, writes encrypted archives to Türkiye-resident S3, and sends Telegram/Healthchecks.io HTTP requests.

## Verification
- Run: `bash -n infra/scripts/*.sh`
