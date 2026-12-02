# Infrastructure & Operations Runbook (`infra/`)

Target host: **Türkiye-resident 16 GB RAM / 4–6 vCPU / 160 GB NVMe VPS**.

## 1. Host Hardening & Network Isolation
1. Enroll host in WireGuard/Tailscale mesh.
2. Configure `ufw` to allow **only** WireGuard UDP, TCP 80 (ACME), and TCP 443 (Caddy). Bind SSH, TwentyCRM (`crm.internal`), and n8n UI (`n8n.internal`) strictly to the WireGuard IP.
3. Enable `1–2 GB` `zram` or encrypted swap as an OOM safety valve alongside explicit `NODE_OPTIONS` and `mem_limit` caps.
4. Set Docker daemon log rotation (`/etc/docker/daemon.json`): `max-size: "10m"`, `max-file: "3"`.

## 2. Gate 0 Launch (Days 1–5 — Without n8n)
```bash
cp infra/.env.example infra/.env
# Fill secrets in infra/.env (never commit)
docker compose -f infra/docker-compose.yml up -d
```

## 3. Gate 1 Activation (Weeks 2–4 — Enable n8n)
```bash
docker compose -f infra/docker-compose.yml --profile automation up -d
```

## 4. Monthly 30-Minute Pinned-Digest Upgrade
1. Run `infra/scripts/backup_nightly.sh` and `infra/scripts/verify_restore.sh`.
2. Update pinned image tags/digests in `infra/docker-compose.yml` (never `:latest`).
3. Pull and recreate containers; verify `System Canary` and `dead_letter_events`.

## 5. Kill-Switch Recovery
```bash
docker compose -f infra/docker-compose.yml stop n8n
```
TwentyCRM remains usable over WireGuard and Cal.com continues confirming bookings by email. Restore previous workflow JSON from Git via `n8n import:workflow --input=<file>` during the Friday ops block.

## Subdirectories & Boundaries
- `postgres`: [./postgres/README.md](./postgres/README.md) - PostgreSQL 16 `NOSUPERUSER` role and database initialization.
- `scripts`: [./scripts/README.md](./scripts/README.md) - Nightly encrypted backups, monthly restore drills, 15-min host watchdog, and n8n Git-sync export.

