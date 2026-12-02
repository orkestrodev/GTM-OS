# NexValens Phase 1 GTM Operating System (`GTM-OS`)

Sovereign, minimal-ops go-to-market operating system for **NexValens** (Phase 1: Months 1–4), designed for one commercial operator (`<=2 hours/week` infrastructure maintenance, `>=4 hours/day` direct selling) supported by engineering co-founders (`>=80%` of Tier 1 harness and Tier 2 VPC delivery).

## Architecture Overview

* **Sovereign Core (Türkiye-Resident 16 GB VPS):** Pinned TwentyCRM (canonical source of truth), self-hosted Cal.com (`book.nexvalens.com`), PostgreSQL 16 (`twenty_db`, `calcom_db`, `n8n_db` with `NOSUPERUSER` role isolation), Redis 7, and Caddy reverse proxy. Admin UIs are restricted to WireGuard/Tailscale.
* **Deferred & Capped Automation:** n8n (`--profile automation`, enabled at Gate 1) is hard-capped at `<=3` business workflows (`wf-01-intake`, `wf-02-credit-alerts`, `wf-03-friday-kpi`) plus `wf-00-error-dlq`.
* **Kill-Switch Independence:** If n8n fails mid-week or ops load exceeds `2 hours/week`, run:
  ```bash
  docker compose -f infra/docker-compose.yml stop n8n
  ```
  TwentyCRM remains operational over WireGuard, Cal.com confirms bookings by email, and `/diagnostic` degrades synchronously to `mailto:diagnostic@nexvalens.com` (note: `wf-00-error-dlq` pauses while `n8n` is stopped).

## Repository Navigation

* **[Step-by-Step User Guide](./USER_GUIDE.md)** *(Start here for Day-1 setup and weekly ops)*
* [Design Document](./docs/designs/nexvalens-phase1-gtm-os.md) & [Design Index](./docs/designs/SITEMAP.md)
* [Infrastructure & Ops Runbook](./infra/README.md)
* [CRM Schema & Governance](./crm/README.md)
* [n8n Workflows & Rollback](./workflows/README.md)
* [Local Operator Workbench](./workbench/README.md)
* [Commercial Playbooks](./playbooks/README.md)
