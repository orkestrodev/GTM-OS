# NexValens Phase 1 GTM Operating System — Step-by-Step User Guide

This guide walks you step by step from a blank slate (Day 1) through Month 4 execution using `orkestrodev/GTM-OS`. Follow the phases in strict order so infrastructure setup never blocks selling and domain warmup starts on Day 1.

## Before You Start: Operating Rules

Keep these four guardrails active at all times:

1. **Time & Budget Caps:** Spend **<=2 hours/week** on infrastructure ops, **>=4 hours/day** on commercial work, **€0** on paid ads, and **~€100/month** on GTM add-ons (2 lookalike domains, EU/Swiss cold mailboxes, starter EU transactional SMTP relay, email verification credits, optional Firecrawl Hobby; Türkiye VPS/backups and LLM API costs are budgeted separately).
2. **Primary Domain Protection:** Never send cold outreach from `nexvalens.com`. Keep `nexvalens.com` strictly for warm 1:1 conversations, proposals, NDAs, and invoices.
3. **Commercial vs. Delivery Air-Gap:** Never sync `delivery@nexvalens.com` to TwentyCRM or n8n. Client NDAs, staging endpoints, prompts, and Tier 1/2 reports stay strictly in isolated per-client delivery workspaces.
4. **Kill-Switch Rule:** If n8n fails mid-week or ops load exceeds `2 hours/week`, stop n8n immediately (`docker compose -f infra/docker-compose.yml stop n8n`) and keep selling manually in TwentyCRM until Friday.

---

## Part 1 — Gate 0: Blank-Slate Setup (Days 1–5, No n8n Yet)

### Step 1.1: Register Domains & Start Email Warmup (Day 1 Morning — Do First)
Domain warmup requires 14–21 calendar days regardless of engineering speed. Start this before touching servers.

1. Register **2 secondary lookalike domains**:
   * **Domain A (Track 1 — Türkiye):** Turkish fintech and mid-market AI builders.
   * **Domain B (Track 2 — Displaced SaaS):** Series A–C teams replacing archived LLM Guard or acquired Promptfoo.
2. Provision **3–4 hosted mailboxes** across those two domains on an EU/Swiss privacy-first mail host (e.g., Infomaniak or Mailbox.org).
3. Configure an EU starter transactional SMTP relay (e.g., Scaleway TEM) on subdomain `mail.nexvalens.com` strictly for Cal.com confirmations and one-time simulator PDF deliveries (never cold outreach).
4. Create an isolated **`delivery@nexvalens.com`** mailbox and confirm it is **not** connected to TwentyCRM or n8n.
5. Apply every DNS record from [infra/dns/email_dns_blueprint.md](./infra/dns/email_dns_blueprint.md):
   * SPF (`<=10` lookups, `-all`), 2048-bit aligned DKIM, DMARC (`p=reject` on `nexvalens.com`; `p=quarantine` during Days 1–21 warmup on secondary domains, then `p=reject`), MTA-STS, and TLS-RPT.
   * Point DMARC `rua=` to Cloudflare DMARC Management or Postmark Free Weekly Digest.
6. Begin the 21-day manual warmup on both secondary domains (Days 1–7: `5/day`, Days 8–14: `10/day`, Days 15–21: `15/day` via warm threads/seed replies).
7. Send your 1-paragraph Turkish KVKK *Aydınlatma Metni* (privacy notice) plus a note covering EU/Swiss cold mailboxes and the `mail.nexvalens.com` EU relay to local Turkish KVKK counsel for Week 1 sign-off before Turkish cold outreach starts in Week 4.

### Step 1.2: Provision & Harden the Türkiye-Resident 16 GB VPS (Days 1–2)
1. Provision a **Türkiye-resident VPS** (`16 GB RAM / 4–6 vCPU / 160 GB NVMe`) and a **Türkiye-resident S3-compatible bucket** for nightly encrypted off-box backups (configure 30-day object lifecycle on the bucket).
2. Enroll the VPS and your laptop into a **WireGuard or Tailscale** private mesh. Note the VPS WireGuard IP (e.g., `10.0.0.1`).
3. Lock down the host firewall so only WireGuard UDP, TCP 80, and TCP 443 are open publicly:
   ```bash
   sudo ufw default deny incoming
   sudo ufw allow 80/tcp
   sudo ufw allow 443/tcp
   sudo ufw allow <wireguard_udp_port>/udp
   sudo ufw enable
   ```
   Bind SSH strictly to the WireGuard interface and confirm TwentyCRM, n8n UI, Postgres, and Redis are unreachable from the public internet.
4. Enable **`1–2 GB` `zram` or encrypted swap** on the host and configure Docker daemon log rotation (`/etc/docker/daemon.json`: `max-size: "10m"`, `max-file: "3"`).
5. Clone `orkestrodev/GTM-OS` onto the VPS and create your live `.env` file:
   ```bash
   git clone https://github.com/orkestrodev/GTM-OS.git
   cd GTM-OS
   cp infra/.env.example infra/.env
   chmod 600 infra/.env
   ```
6. Fill every secret in `infra/.env` (strong passwords, `WG_BIND_IP`, Cal.com secrets, SMTP relay credentials, Telegram bot token/chat ID, Healthchecks.io URLs, `age` public key, and S3 backup credentials).
7. Before starting Postgres for the first time, update the three `NOSUPERUSER` role passwords inside `infra/postgres/init/01_init_databases.sql` (or apply via `ALTER ROLE` right after startup) so `twenty_user`, `calcom_user`, and `n8n_user` match `infra/.env`.
8. Start the **Gate 0 stack** (TwentyCRM, Cal.com, PostgreSQL 16, Redis 7, Caddy — **no n8n yet**):
   ```bash
   docker compose -f infra/docker-compose.yml up -d
   ```
9. Verify from an external machine (`nmap` or `nc`) that **only** ports 80 and 443 respond publicly, while `https://crm.internal` opens exclusively over WireGuard.

### Step 1.3: Freeze the CRM Schema, Seed Canary & Create Saved Views (Day 2)
1. Open `https://crm.internal` over WireGuard, complete initial workspace setup, and generate a TwentyCRM API token (`TWENTY_API_TOKEN` in `infra/.env` and locally).
2. On your local machine (connected to WireGuard), install the repo CLI tools:
   ```bash
   pip install -e ".[dev]"
   ```
3. Run a dry-run, then apply the frozen Day-1 custom fields and seed `System Canary`:
   ```bash
   export TWENTY_SERVER_URL="https://crm.internal"
   export TWENTY_API_TOKEN="<your_token>"
   python3 crm/scripts/apply_schema.py --dry-run
   python3 crm/scripts/apply_schema.py --apply
   ```
4. Inside TwentyCRM UI, create the **3 saved views** specified in [crm/views/saved_views_spec.md](./crm/views/saved_views_spec.md):
   * `Phase-1 Active Account Funnel`
   * `Qualified Tier 1 Pipeline & Stale >14d Deals`
   * `Credit-Window Conversion Ledger`
5. Prepare your initial account CSV (`domain`, `company_name`, `phase_cohort`, `workweek_profile`, `email`, `data_regime`, `lawful_basis`, `source_provenance` — store strictly inside `local_data/`, which is gitignored) and import idempotently:
   ```bash
   python3 crm/scripts/import_accounts.py --file local_data/phase1_seed.csv --dry-run
   python3 crm/scripts/import_accounts.py --file local_data/phase1_seed.csv --apply
   ```

### Step 1.4: Configure External Monitoring & Nightly Encrypted Backups (Day 2)
1. Create two dead-man's-switch checks on **Healthchecks.io**:
   * **Check #1 (25-hour period):** Daily Synthetic Canary (`HEALTHCHECKS_CANARY_URL`).
   * **Check #2 (25-hour period):** Nightly Off-Box Backup (`HEALTHCHECKS_BACKUP_URL`).
2. Create 5-minute external HTTP + SSL (`<=14 days` expiry) checks on **UptimeRobot / Better Stack** for `nexvalens.com`, `book.nexvalens.com`, and `nexvalens.com/api/sim-event`.
3. Generate an `age` encryption keypair (`age-keygen -o ~/.config/age/key.txt`), store the private key safely offline/password manager, and place the public key in `infra/.env` (`AGE_PUBLIC_KEY`).
4. Install host crons on the Türkiye VPS (`crontab -e`):
   ```cron
   0 3 * * * /path/to/GTM-OS/infra/scripts/backup_nightly.sh >> /var/log/gtm_backup.log 2>&1
   */15 * * * * /path/to/GTM-OS/infra/scripts/host_watchdog.sh >> /var/log/gtm_watchdog.log 2>&1
   ```
5. Run both backup and restore drill once immediately to prove recovery works before storing live pipeline data:
   ```bash
   bash infra/scripts/backup_nightly.sh
   bash infra/scripts/verify_restore.sh
   ```
   Confirm output prints `Restore Drill PASS` and Healthchecks.io #2 turns green.

### Step 1.5: Set Up the Local AI Workbench With Fail-Closed ASGard Proxy (Days 2–3)
1. Launch a local **NexValens ASGard** instance configured with [workbench/asgard/claude_code_proxy_policy.yaml](./workbench/asgard/claude_code_proxy_policy.yaml) (redacts `email`, `phone`, `person_name`, `tckn`, `iban`, and API keys before external LLM calls).
2. Point local Claude Code's outbound proxy/base URL at local ASGard and run two verification checks with your engineering co-founders:
   * **Fail-closed test:** Stop local ASGard -> verify Claude Code refuses outbound LLM requests.
   * **SSE streaming + redaction test:** Restart local ASGard -> verify interactive Anthropic SSE streaming works and a synthetic PII string is redacted before egress and written to `./local_data/claude_code_asgard.asgard.log`.
   * *Week-1 Fallback:* If Anthropic SSE streaming in local ASGard is not resolved by end of Week 1, pause Claude Code GTM drafting and run manual company research until engineering resolves it.

### Step 1.6: Start Selling Immediately (Days 3–5 — Manual Sprint)
Do **not** wait for n8n or domain warmup to start booking meetings.

1. Check your co-founders' LinkedIn 1st-degree connections against your Turkish mid-market, fintech, and banking targets.
2. Send **Co-Founder Warm Intro Brief #1** using the exact template in [playbooks/cofounder_warm_intro_brief.md](./playbooks/cofounder_warm_intro_brief.md) (max 3–5 pre-verified targets per co-founder, zero searching required on their end).
3. Log your first **15–20 manual outreaches and warm intro threads** directly in TwentyCRM.
4. Keep `/diagnostic` on `nexvalens.com` running in `mailto:diagnostic@nexvalens.com` mode during Week 1 until n8n activates in Gate 1.

---

## Part 2 — Gate 1: Enable Capped Automation & Launch Cold Dual-Track (Weeks 2–4)

### Step 2.1: Connect `nexvalens.com` Edge Rewrite & Cal.com Embed (Week 2)
Follow [integrations/diagnostic/diagnostic_page_spec.md](./integrations/diagnostic/diagnostic_page_spec.md) on the `nexvalens.com` repository/edge:

1. Configure your `nexvalens.com` edge proxy (e.g., Cloudflare/reverse proxy) to rewrite `POST https://nexvalens.com/api/sim-event` to Caddy on the Türkiye VPS, enforcing **`20 req/min/IP` edge rate limiting** and **Cloudflare Turnstile** on browser requests.
2. Enforce a hard **`$25/day`** spend ceiling on any live simulator LLM endpoint, zero third-party cookies, and zero retention of user-pasted prompts.
3. Update `/diagnostic` on `nexvalens.com` to embed self-hosted Cal.com (`https://book.nexvalens.com`), pass `?scenarios=&framework=&ref=<sim_token>` from the simulator `>=2`-run bottom bar, display the sovereignty trust strip + 1-click Mutual NDA link, and fall back synchronously to `mailto:diagnostic@nexvalens.com` on error.

### Step 2.2: Activate n8n (`--profile automation`) & Wire Workflows (Weeks 2–3)
1. Enable the `automation` profile on the Türkiye VPS:
   ```bash
   docker compose -f infra/docker-compose.yml --profile automation up -d
   ```
2. Open `https://n8n.internal` over WireGuard and import the 4 Git-versioned workflows from `workflows/n8n/` (`wf-00-error-dlq.json` first, then `wf-01-intake.json`, `wf-02-credit-alerts.json`, `wf-03-friday-kpi.json`).
3. Confirm in n8n UI that `wf-01..03` all bind `wf-00-error-dlq` as their Error Workflow and connect Postgres (`n8n_user`) and Telegram credentials from `infra/.env`.
4. In Cal.com (`https://book.nexvalens.com`), create a webhook pointing to `wf-01-intake` for `BOOKING_CREATED` signed with `CALCOM_WEBHOOK_SECRET`.
5. In GitHub (`orkestrodev/GTM-OS` -> Settings -> Secrets -> Actions), add `WEBHOOK_SIGNING_SECRET` matching `infra/.env`.
6. Manually trigger `.github/workflows/daily_canary.yml` in GitHub Actions and confirm:
   * HTTP 200 response from `https://nexvalens.com/api/sim-event`,
   * `System Canary.last_seen_at` updates in TwentyCRM, and
   * Healthchecks.io #1 turns green.
7. Add the nightly anti-drift workflow export to VPS crontab:
   ```cron
   30 3 * * * /path/to/GTM-OS/infra/scripts/export_n8n_workflows.sh >> /var/log/gtm_n8n_export.log 2>&1
   ```

### Step 2.3: Pass Gate 1 & Launch Cold Outreach (Week 3–4)
Before sending your first cold email, verify every Gate 1 check:

1. **Seed Inbox Test:** Send 1 plain-text test email from each warmed secondary domain to personal Microsoft 365 and Gmail test accounts. Confirm **`>90%` primary inbox placement** (not Junk/Quarantine).
2. **Email Verification Gate:** Curate decision-maker work emails manually (never scrape LinkedIn or personal emails) and verify via your verification credits:
   ```bash
   python3 workbench/scripts/verify_emails_batch.py --dry-run
   python3 workbench/scripts/verify_emails_batch.py --apply
   ```
   Do **not** send if projected bounce risk exceeds **`2%`**.
3. **KVKK Counsel Check:** Confirm your 1-paragraph *Aydınlatma Metni* is approved before sending cold emails to Turkish prospects.
4. **Start Dual-Track Cold Outreach:**
   * **Hard Cap:** `<=15–25` plain-text 1:1 emails/day/mailbox (including follow-ups).
   * **Zero Tracking & Clean Touch 1:** No open pixels, no click-tracking redirects, and **no live attack-simulator links in cold Touch 1** (share tokenized simulator links only after a reply or warm intro).
   * **Track 1 (TR Fintech/Mid-Market):** Short, role-specific KVKK/ISO 42001 runtime guardrail outreach.
   * **Track 2 (Displaced Promptfoo/LLM Guard SaaS):** Offer a free 48-hour `promptfooconfig.yaml` / LLM Guard blind-spot diff showing SQL/MCP runtime gaps.
   * Immediately log any unsubscribe or bounce in TwentyCRM (`contact_consent_status = do_not_contact` or `email_status = Bounced`) so the monotonic suppression latch locks it permanently.

---

## Part 3 — Your Daily & Weekly Operating Routine (Months 1–4)

### Monday 08:30 — Co-Founder Warm Intro Ritual (20 Minutes)
1. Send each co-founder their weekly brief (3–5 pre-verified 1st-degree targets prepared on Friday) using [playbooks/cofounder_warm_intro_brief.md](./playbooks/cofounder_warm_intro_brief.md).
2. Ask them to reply with 1 word per target: `SENT | WEAK TIE | NOT NOW`.
3. Target **20–35 warm intros across Weeks 1–3** to sign Diagnostics #1–#2 by **Week 5–6**.

### Monday–Thursday — Two-Mode Daily Commercial Cadence (`>=4 hrs/day`)

#### Mode A: Selling Mode (0 Active Diagnostics)
* **`09:00–10:30` (90m) — Outbound & Warm Follow-Ups:** Send 10–15 tailored plain-text 1:1 emails/DMs across Track 1 and Track 2; follow up active warm threads on email/WhatsApp/LinkedIn.
* **`10:30–12:00` (90m) — Live Calls:** Run 15-min Stage 1 Triage calls, 30-min Stage 2 Scoping calls, and co-founder warm intro handoffs.
* **`13:30–14:15` (45m) — Native Proof Content (1–2x/Week):** Turn a real simulator trace or anonymized diagnostic exploit into a concise native LinkedIn technical post (use LinkedIn's built-in scheduler).
* **`14:15–14:30` (15m) — CRM Shutdown:** Update active Opportunity stages, next-action dates, and paste important WhatsApp/LinkedIn snippets into TwentyCRM Notes (never log cold non-replies field-by-field).

#### Mode B: Delivery Surge Mode (`WIP <= 1` Active Execution / `WIP <= 2` Total With Pre-Kickoff Prep)
* **`09:00–10:30` (90m) — Protected Pipeline Floor (Non-Negotiable):** Active demos, warm intros, and follow-ups only—never let delivery zero out prospecting.
* **`10:30–14:30+` — Diagnostic Coordination:** Coordinate client schema intake, executive readout prep, and Tier 2 SOW drafting (`<=8–15 hrs` total operator time per diagnostic) while engineering co-founders execute `>=80%` of the automated harness.
* Drop LinkedIn to **1x/week** using an anonymized exploit lesson from the live diagnostic.

### Friday 15:00–17:00 — Fixed 2-Hour Ops & Research Block (Hard Stop)
1. **15:00–15:15 (15m) — Health, Deliverability & DLQ Check:**
   * Confirm both **Healthchecks.io** indicators are green (Daily Canary + Nightly Backup) and 0 unresolved Telegram alerts.
   * Confirm `n8n_db.dead_letter_events` has 0 unprocessed rows.
   * Scan weekly DMARC digest (`>98%` SPF/DKIM pass) + run your 1-email M365 & Gmail seed test + verify bounce rate `<2%`.
2. **15:15–15:45 (30m) — KPI Review & Co-Founder Loop Closure:**
   * Read the **4 Low-N Execution Counters** delivered by `wf-03-friday-kpi` (or inspect the 3 saved TwentyCRM views directly):
     1. Weekly Triage & `>=2`-persona Scoping calls held.
     2. Phase-1 Active Account Funnel counts.
     3. Qualified Tier 1 Pipeline (Normalized EUR), paid count, median days to kickoff, and stale `>14d` deals.
     4. Credit-Window Conversion Ledger.
   * Send a 3-line Friday status update to co-founders on every warm intro they made that week.
3. **15:45–16:45 (60m) — Public Company-Signal Batch & Monday Brief Prep:**
   * Run public company-only signal collection (zero LinkedIn or PII):
     ```bash
     python3 workbench/scripts/public_signal_collector.py \
       --companies local_data/next_10_companies.csv \
       --output local_data/weekly_dossiers/ \
       --provider local
     ```
   * Manually curate decision-maker contacts, verify emails (`verify_emails_batch.py`), import via `import_accounts.py`, and draft Monday's Co-Founder Warm Intro Brief through local ASGard-proxied Claude Code.
4. **16:45–17:00 (15m) — Maintenance Cap Check:** Fix any small issue. If ops exceeded `2 hours/week` for two straight weeks, run `docker compose -f infra/docker-compose.yml stop n8n` and freeze automation changes.

### Week 3–4 Optional Accelerators
* **48-Hour Displaced-SaaS Blind-Spot Diff** (after prospect voluntarily shares their config):
  ```bash
  python3 workbench/scripts/promptfoo_diff_cli.py \
    --input local_data/prospect_promptfooconfig.yaml \
    --out local_data/prospect_diff_report.md
  ```
* **Unlisted Per-Account Simulator Sandbox** (only after reply or warm intro; expires in 21 days):
  ```bash
  python3 workbench/scripts/generate_sandbox_config.py \
    --company-slug acme-fintech \
    --template tr_banking_sql_mcp \
    --ttl-days 21 \
    --out local_data/acme_sandbox.json
  ```

---

## Part 4 — Running the Conversion Funnel (First Touch -> Tier 2 ASGard)

Follow [playbooks/two_stage_sales_protocol.md](./playbooks/two_stage_sales_protocol.md) and [playbooks/diagnostic_harness_runbook.md](./playbooks/diagnostic_harness_runbook.md):

1. **5-Minute Disqualification:** Immediately disqualify global Fortune 500s locked into wall-to-wall Palo Alto/Check Point/Microsoft ELAs or teams with zero staging/production AI agents.
2. **Stage 1 — 15-Minute Single-Persona Proof & Triage Call (1 Buyer Allowed):**
   * Meet one qualified champion (Director/VP/C-level or warm intro with an active LLM/agent).
   * Walk through **1 threat scenario** matching their role (do not dump both products).
   * Same day by 17:00: email a tailored **1-page CISO/Compliance Exposure Memo + 90-second clip** so they can justify inviting their CISO/DPO to Stage 2.
3. **Stage 2 — 30-Minute Multi-Persona Scoping Call (`>=2` Personas Enforced Here):**
   * Agenda: 10m architecture/latency (CTO), 10m VPC isolation + audit evidence (CISO/DPO), 10m zero-access Tier 1 scope, NDA, and start date.
   * Scope Tier 1 strictly as **zero production access / zero live PII** (synthetic staging or sanitized DDL/MCP tool schemas).
4. **Tier 1 Execution & Conversion Readout (5–10 Business Days):**
   * Move all NDAs, schemas, and artifacts to `delivery@nexvalens.com` and an isolated client workspace.
   * Engineering co-founders run `>=80%` of the automated Model Validation harness.
   * Deliver two client artifacts jointly to CTO + CISO + DPO: (a) **Blast-Radius Report** mapped to KVKK/ISO 42001/EU AI Act/SAMA, and (b) a **pre-verified executable ASGard Policy Pack** plus a pre-drafted Tier 2 SOW proposing **Weeks 1–2 in non-blocking Shadow/Observe Mode** with the 50% Tier 1 credit valid for **45–60 days**.
   * In TwentyCRM: create a linked child `tier_2_asgard` Opportunity (`parent_opportunity_id` = Tier 1 UUID), stamp `tier1_delivered_at` and `tier2_credit_expires_at` (`wf-02-credit-alerts` will notify you at Days 14, 30, and 45).
   * Extract 1 sanitized, anonymized exploit brief for next week's native LinkedIn post.
5. **Ad-Hoc M1–M4 Referrals:** If a trusted third party organically brings a buyer during Months 1–4, use a simple 1-page **10–15% cash-on-collection** referral note. Do not build a formal partner program until Gate 2.

---

## Part 5 — Troubleshooting, Monthly Drills & Scaling Gates

### Emergency Commands (Copy-Paste Reference)
* **Stop n8n Immediately (Kill-Switch):**
  ```bash
  docker compose -f infra/docker-compose.yml stop n8n
  ```
* **Inspect Failed Webhook Payloads (`dead_letter_events`):**
  ```bash
  docker compose -f infra/docker-compose.yml exec postgres \
    psql -U n8n_user -d n8n_db -c "SELECT id, received_at, workflow_name, http_status, error_message FROM dead_letter_events ORDER BY id DESC LIMIT 20;"
  ```
* **Roll Back a Broken n8n Workflow from Git:**
  ```bash
  git checkout <known-good-tag> -- workflows/n8n/
  docker compose -f infra/docker-compose.yml exec -T n8n \
    n8n import:workflow --input=/workflows/wf-01-intake.json
  ```
* **Validate Repo Configs & Unit Tests Locally:**
  ```bash
  ruff check crm workbench tests
  pytest tests/ --cov=crm --cov=workbench --cov-fail-under=85
  docker compose -f infra/docker-compose.yml --profile automation config --quiet
  ```

### Monthly 30-Minute Maintenance Window
1. Run `bash infra/scripts/backup_nightly.sh` and `bash infra/scripts/verify_restore.sh` (must print `Restore Drill PASS`).
2. Bump pinned image versions in `infra/docker-compose.yml` only if security patches are needed (never `:latest`), recreate containers, and confirm Healthchecks.io #1 canary passes.

### When to Unlock Phase 2 (GCC) & Phase 3 (EU)
Never expand based on calendar dates alone—verify every checkbox in [playbooks/phase_gates_checklist.md](./playbooks/phase_gates_checklist.md):

* **Gate 2 (Unlock Phase 2 GCC & Partners):** `>=4` Tier 1 Diagnostics completed, `>=1` Tier 2 signed, delivery staffed so commercial work stays `>=3–4 hrs/day`, `SUN_THU` workweek + `reporting_amount_eur` rollups verified, dedicated GCC domain warmed `>=14 days`. Only unlock Listmonk (`briefings.nexvalens.com`) if opted-in subscribers `>200` and ops stays `<=1.5 hrs/week`.
* **Gate 3 (Unlock Phase 3 EU Annex III):** `<15-minute` GDPR Art. 17 cross-store erasure drill tested, `DE`/`AT` UWG §7 cold-email country block enforced in TwentyCRM, and read-filtered Partner Portal unlocked only if active partners `>=5` and deal registrations `>=3/month` while ops stays `<=2 hrs/week`.
