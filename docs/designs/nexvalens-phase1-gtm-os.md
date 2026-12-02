# NexValens Phase 1 GTM Operating System & Sovereign Acquisition System

*   **Author:** Jawad
*   **Status:** Draft
*   **Date:** 2026-12-01

--------------------------------------------------------------------------------

## Overview

NexValens has three production-ready software assets today: the **Model Validation Platform** (pre-deployment red-teaming and neutral multi-model evaluation), **NexValens ASGard** (inline runtime guardrails over SQL, APIs, databases, and Model Context Protocol [MCP] tools producing tamper-evident logs mapped to ISO/IEC 42001, EU AI Act Articles 12 and 14, Saudi Central Bank Cyber Security Framework [SAMA CSF], and Saudi National Cybersecurity Authority Essential Cybersecurity Controls [NCA ECC]), and dual interactive attack simulators live on `nexvalens.com`. What does not exist yet is a client acquisition system or self-hosted go-to-market (GTM) operating stack to turn those assets into repeatable revenue.

This design defines the **NexValens Phase 1 (Months 1–4) GTM Operating System**: a minimal, sovereign, self-hosted GTM software core paired with a disciplined, founder-led acquisition workflow operated by one commercial operator (`<=2 hours/week` infrastructure maintenance, `>=4 hours/day` direct selling) supported by engineering co-founders who own `>=80%` of technical delivery. The design establishes a Türkiye-resident TwentyCRM system of record, deferred and hard-capped n8n automation (`<=3` workflows), isolated secondary outbound email domains, privacy-safe tokenized simulator attribution, and a sequenced Dual-Track acquisition motion designed to generate **at least 4 completed paid Tier 1 Diagnostics** and **at least 1 Tier 2 ASGard VPC deployment conversion** within 4 months on `€0` paid ad spend and a ~€100/month GTM add-on budget (excluding VPS/backups and LLM inference API costs).

## The Problem

Starting from a blank slate with one commercial operator, strict data-sovereignty constraints, and `€0` paid media spend exposes five coupled failure modes in standard enterprise GTM stacks:

1.  **Tool Sprawl Breaks Solo-Operator Maintenance Caps:** A conventional self-hosted GTM stack (TwentyCRM, n8n, OpenGTM, Firecrawl, Mautic, Chatwoot, Postiz, plus agent pipelines) splits canonical lead state and opt-out records across 7+ datastores and requires continuous container patching, webhook debugging, and queue tuning. For `<1,000` leads over 6 months and a `<=2 hours/week` maintenance cap, multi-tool orchestration burns selling time without creating pipeline.
2.  **Calendar & Segment Physics Undermine a 4-Month Revenue Bar:** Months 1–4 span roughly 17 weeks (~85 business days). Reaching a Tier 2 conversion by Day 85 requires signing Diagnostic #1 by Week 7–8. Because secondary outbound email domains require 14–21 days of warmup and Tier-1 Turkish banks frequently require 60–120+ days for procurement and InfoSec clearance even below formal RFP thresholds, relying solely on cold outreach against ~55–65 named accounts cannot mathematically hit 4 completed diagnostics in 4 months.
3.  **Premature Multi-Threading & Offline-to-Inline Trust Chasm:** Requiring `>=2` senior executives (CTO, CISO, DPO) on a cold first 15-minute call kills conversion due to internal political friction and 10–21 day calendar delays. Later in the funnel, buyers who pay €4k–€6k for an offline red-team PDF hesitate to place a young vendor's inline proxy (ASGard) in the critical path of production SQL databases and MCP tools within a rigid 30-day credit cliff.
4.  **Deliverability & Compliance Hypocrisy Risks:** NexValens sells regulatory assurance to CISOs and DPOs. Sending cold outbound from `nexvalens.com` risks poisoning deliverability for active proposals and NDAs; self-hosting cold SMTP on a fresh cloud IP gets silently quarantined by Proofpoint, Mimecast, and Microsoft Defender; hosting Turkish corporate emails (`name@company.com.tr`) outside Türkiye or sending unredacted PII into remote US LLM APIs violates the 2024 Turkish Personal Data Protection Law (KVKK, Law No. 6698) Article 9 cross-border transfer rules; and third-party reverse-IP trackers or US SaaS booking embeds on `nexvalens.com` undermine sovereignty credibility during buyer technical vetting.
5.  **Broken Small-N Telemetry & Premature Channel Complexity:** Weekly percentage KPIs (`Simulator-to-Demo %`, `Tier 1 -> Tier 2 >=60%`) produce meaningless statistical noise at `N = 1–15`, while building formal partner deal-registration portals before having 2–3 direct case studies diverts scarce selling hours into unproductive recruitment calls.

**Proposed Solution:** Deploy a single Türkiye-resident, pinned **TwentyCRM** instance behind WireGuard/Tailscale as the sole canonical source of truth (frozen multi-currency/jurisdiction schema on standard objects), add **n8n** only after Week 1 outreach begins (capped at `<=3` Git-backed workflows with a global Error Workflow and external Healthchecks.io canary), isolate cold email onto two warmed secondary domains using EU/TR-compliant hosted mailboxes, separate all diagnostic delivery artifacts from the CRM, convert public simulators into tokenized zero-tracker sandboxes with a sovereign `/diagnostic` handoff, and run a **Dual-Track Sequenced** acquisition motion anchored by weekly Co-Founder Warm Intro Briefs, a code-first Promptfoo/LLM Guard migration wedge, two-stage multi-threading, and executable ASGard Policy Packs rolling into Shadow-Mode Tier 2 deployments.

## Goals

*   **Commercial Revenue Outcomes (Month 4 Exit Bar):**
    *   Complete at least **4 paid Tier 1 AI Red-Team & Blast-Radius Diagnostics** (€4k–€6k TR / €7.5k–€10k EU / \$7.5k–\$10k mid-market SaaS) within Months 1–4.
    *   Convert at least **1 completed Tier 1 Diagnostic into a signed Tier 2 Pilot-to-Production ASGard VPC Deployment** (€12k–€20k TR / €20k–€35k EU) within Months 1–4.
*   **Operator & Delivery Capacity Boundaries:**
    *   Keep ongoing GTM infrastructure maintenance strictly at or below **2 hours/week** (verified for 3 consecutive weeks by Gate 1).
    *   Protect at least **4 hours/day (20+ hours/week)** of commercial execution by offloading `>=80%` of automated Tier 1 harness execution and Tier 2 VPC deployment hours to engineering co-founders and capping active diagnostic WIP at **1 concurrent engagement per 2-week slot** per commercial coordinator.
    *   Keep Phase 1 GTM add-on cash spend within **~€100/month** (covering secondary outbound domains, basic hosted mailboxes, starter transactional SMTP relay, email verification credits, and optional public company-signal tooling; excluding Türkiye-resident VPS/backups and LLM inference API costs) and `€0` paid ad spend in Months 1–4.
*   **Sovereignty, Deliverability & Data Isolation:**
    *   Host 100% of Turkish commercial prospect records inside a **Türkiye-resident VPS** behind WireGuard/Tailscale (zero public CRM/n8n admin exposure), avoiding KVKK Article 9 cross-border transfer filings for CRM storage.
    *   Enforce a strict boundary between commercial GTM systems and client delivery artifacts: zero NDAs, staging endpoints, client prompts, or red-team findings ever enter TwentyCRM, n8n logs, or unredacted remote LLM calls.
    *   Protect primary domain `nexvalens.com` reputation by running all cold outreach strictly from 2 warmed secondary lookalike domains at `<2%` hard bounce rate and `>90%` seed inbox placement on M365 and Google gateways.
*   **Low-N Telemetry & Metric-Gated Regional Readiness:**
    *   Replace noisy small-N weekly percentages with 4 CRM-native execution counters (weekly triage/scoping calls held, Phase-1 active account funnel counts, normalized-EUR qualified Tier 1 pipeline + median days to kickoff, and a credit-window conversion ledger).
    *   Freeze a backward-compatible CRM data model on Day 1 (`EUR`/`TRY`/`USD` frozen FX snapshots, `MON_FRI`/`SUN_THU` workweek profiles, `data_regime`, `lawful_basis`, and `contact_consent_status`) so Phase 2 (GCC) and Phase 3 (EU Annex III) unlock cleanly on metric gates without schema rewrites.

## Non-Goals

*   **Excluded GTM Tools (Months 1–4):** Deploying Mautic (marketing automation), Chatwoot (live simulator chat), Postiz (social scheduling), or always-on OpenGTM orchestration. Re-evaluating Listmonk is explicitly gated on `>200` opted-in subscribers and `<=1.5 hours/week` infra load in Phase 2+.
*   **Self-Hosted Cold Outbound SMTP:** Operating Postfix, Mailcow, or Stalwart on VPS IPs for cold outreach.
*   **Formal Partner Channel & Portal (Months 1–4):** Recruiting a multi-archetype partner network, building a self-serve partner deal-registration portal, or carrying a Month 4 `>=1 active partner` KPI. Any ad-hoc third-party intro in Months 1–4 uses a 1-page 10–15% cash-on-collection referral note only.
*   **Paid Media & Long-Tail SEO Libraries (Months 1–4):** Running LinkedIn Thought Leader Ads, LinkedIn Sales Navigator subscriptions, or writing broad multi-page Answer Engine Optimization / Generative Engine Optimization (AEO/GEO) comparison libraries before Month 5.
*   **Surveillance Tracking & Automated PII Scraping:** Using third-party reverse-IP visitor deanonymizers (e.g., RB2B, Clearbit), US-hosted scheduling/tracking widgets on `nexvalens.com`, automated LinkedIn scraping, or unsupervised multi-step cold email drips.
*   **Standalone Advisory Sales:** Pitching Tier 2.5 Enterprise AI Operating Model & Enablement outside of existing Tier 2/3 software customers.

## Open Questions

*   **Question 1 — Turkish KVKK *Aydınlatma Metni*, EU/CH Mailbox & EU Transactional Relay Review Timing:** Confirm whether local KVKK counsel can review the 1-paragraph B2B *Aydınlatma Metni* (privacy notice), outbound legitimate-interest basis, and any Standard Contract implication of sending Turkish cold outreach via EU/Swiss-hosted secondary mailboxes and `mail.nexvalens.com` booking confirmations via an EU transactional SMTP relay (Scaleway TEM) during Week 1 before TR cold emails start in Week 4 (after domain warmup).
*   **Question 2 — Türkiye-Resident 16 GB VPS & Off-Box Backup Vendor Selection:** Confirm the specific Türkiye-resident cloud/VPS host and matching Türkiye-resident encrypted object-storage target for nightly off-box `pg_dump` backups before Day-1 provisioning.
*   **Question 3 — Local ASGard Proxy Streaming Compatibility with Claude Code:** Engineering co-founders must confirm during Week 1 setup that local NexValens ASGard proxy handles Anthropic SSE/streaming responses cleanly without breaking Claude Code interactive sessions.

## Critical User Journeys (CUJs)

### CUJ 1: Co-Founder Warm Intro to Paid Tier 1 Diagnostic (Weeks 1–8 Fast Path)

*   **Given**: Jawad has pre-verified 3–5 1st-degree connections in a co-founder's network who lead AI engineering, security, or compliance at a target Turkish fintech, enterprise AI team, or bank; TwentyCRM is live on the Türkiye-resident VPS with the target `Company` and `Person` records created; `delivery@nexvalens.com` is isolated from CRM sync.
*   **When**: On Monday at 08:30, Jawad sends the structured Co-Founder Warm Intro Brief containing each target's verified trigger, a non-salesy meeting goal (15-minute technical walkthrough or 2026 AI SQL/MCP risk benchmark), and a copy-paste double opt-in script; the co-founder secures opt-in and introduces Jawad; Jawad runs a 15-minute Stage 1 Single-Persona Proof & Triage Call using a relevant simulator scenario, emails a tailored 1-page CISO/Compliance Exposure Memo the same day, and conducts a 30-minute Stage 2 Multi-Persona Scoping Call (`>=2` personas) proposing a zero-access 10-day Tier 1 Diagnostic (synthetic staging endpoint or sanitized DDL/MCP schemas).
*   **Then**: The client signs the fixed-scope Tier 1 SOW and Mutual NDA inside Weeks 3–8 (below formal RFP thresholds); TwentyCRM logs a `tier_1_diagnostic` `Opportunity` with frozen `reporting_amount_eur` and `first_touch_source = CoFounder_Intro`; engineering co-founders kick off the automated Model Validation harness inside an isolated client workspace while zero NDA or staging data enters TwentyCRM; Jawad sends a 3-line Friday status update to the referring co-founder.

### CUJ 2: Displaced Mid-Market SaaS Cold Outreach & Config-Diff Wedge

*   **Given**: Two secondary outbound lookalike domains have completed 14–21 days of warmup (`>90%` seed inbox placement on M365 and Google, SPF/DKIM/DMARC verified); Jawad has used public company-signal research (GitHub repos, docs, job posts—zero personal PII scraping) to identify Series A–C SaaS engineering teams using archived LLM Guard or acquired Promptfoo, curated CTO/Head of AI contacts manually, and verified emails (`<2%` hard bounce threshold).
*   **When**: Jawad sends a plain-text 1:1 email (`<=15–25/day/mailbox`, zero tracking pixels, zero live attack-simulator links in Touch 1) offering a free 48-hour `promptfooconfig.yaml` / LLM Guard blind-spot diff showing runtime SQL/API/MCP vulnerabilities legacy text scanners miss; the prospect replies with interest; Jawad shares a tokenized unlisted simulator sandbox (`nexvalens.com/s/<opaque-token>`) and runs a Stage 1 Triage Call followed by Stage 2 Scoping.
*   **Then**: Primary domain `nexvalens.com` reputation remains untouched; bounces or opt-outs immediately flip `contact_consent_status = do_not_contact` in TwentyCRM (monotonic suppression latch); qualified SaaS teams convert into paid Tier 1 validation or Tier 2 ASGard deployment within 2–6 weeks, generating live latency and block-rate proof for slower Turkish regulated accounts.

### CUJ 3: Tokenized Simulator Exploration to Sovereign `/diagnostic` Booking

*   **Given**: `nexvalens.com` serves 3 threat-first simulator scenarios (SQL/MCP runtime block, Promptfoo/LLM Guard CI red-team diff, ISO 42001/KVKK/EU AI Act audit log inspection) behind a same-origin proxy (`/api/sim-event`) with Cloudflare Turnstile, IP rate limits, a `\$25/day` LLM cap, zero third-party cookies, and zero prompt retention; n8n workflow #1 (simulator/booking intake) and its global Error Workflow are active.
*   **When**: A target CTO or CISO opens an unlisted tokenized link (`nexvalens.com/s/<opaque-token>`) and runs `>=2` attack scenarios (or forwards the link internally to a colleague, generating multi-session hits on the same opaque token), then clicks the non-blocking in-simulator bottom bar (`Scope a 10-Day VPC Diagnostic`) which pre-populates `/diagnostic?scenarios=...&ref=<token>` with max 3 required fields and a 1-click Mutual NDA link.
*   **Then**: Plain server logs and `/api/sim-event` attribute engagement to the matching TwentyCRM `Company.sim_token` without third-party IP trackers; n8n upserts the `Person` and `Opportunity` idempotently without overwriting human-curated CRM notes and alerts Jawad via Telegram/email; if n8n returns non-200, the UI synchronously exposes a direct `mailto:diagnostic@nexvalens.com` fallback and the global Error Workflow writes the payload to `dead_letter_events` so zero high-intent leads are lost.

### CUJ 4: Automated Tier 1 Diagnostic Delivery to Shadow-Mode Tier 2 ASGard Conversion

*   **Given**: A paid Tier 1 Diagnostic is active (`WIP <= 1` concurrent diagnostic per 2-week slot) with engineering co-founders executing `>=80%` of the Model Validation red-team harness against sanitized schemas/staging endpoints inside an isolated client workspace while Jawad protects his daily `09:00–10:30` commercial pipeline floor.
*   **When**: Within 10 business days, NexValens presents the joint executive readout to the CTO, CISO, and DPO delivering (a) reproducible runtime exploit traces mapped to ISO 42001 / KVKK / EU AI Act / SAMA clauses, (b) a **pre-verified executable ASGard Policy Pack** blocking 100% of discovered exploits in replay mode, and (c) a pre-drafted Tier 2 SOW proposing Weeks 1–2 in **non-blocking Shadow/Observe Mode** with the 50% Tier 1 credit valid for **45–60 days** (or triggered on procurement kickoff within 14 days).
*   **Then**: TwentyCRM creates a linked `tier_2_asgard` child `Opportunity` referencing `parent_opportunity_id`, stamps `tier1_delivered_at` and `tier2_credit_expires_at`, and queues n8n workflow #2 (credit-expiry reminder); engineering co-founders lead Tier 2 VPC deployment; and one anonymized exploit/compliance failure brief is extracted as next week's LinkedIn technical proof post.

### CUJ 5: Solo-Operator Friday 2-Hour Ops Maintenance & Kill-Switch Recovery

*   **Given**: Pinned TwentyCRM, pinned self-hosted Cal.com, and capped n8n (`<=3` workflows) run on the Türkiye-resident 16 GB VPS with per-container memory limits, Docker log caps, 7-day n8n execution pruning (`EXECUTIONS_DATA_SAVE_ON_SUCCESS=none`), nightly encrypted off-box `pg_dump` backups, and two external Healthchecks.io dead-man's-switches (daily synthetic canary + nightly backup check).
*   **When**: Every Friday from `15:00–17:00`, Jawad executes the fixed 2-hour ops block (checking both Healthchecks.io indicators, `dead_letter_events == 0`, weekly DMARC digest + M365/Gmail seed test, reviewing the 4 CRM execution counters from n8n workflow #3, and running one 60-minute public company research batch + Monday Co-Founder Brief prep)—OR mid-week an n8n workflow fails after a schema/token change.
*   **Then**: Normal weekly upkeep completes within `<=2 hours/week`; any mid-week n8n failure triggers an immediate Telegram alert and is contained by running `docker compose stop n8n` (kill-switch independence) while Jawad continues selling manually in TwentyCRM and Cal.com keeps confirming bookings by email until the Friday maintenance window, when the previous workflow revision is restored from Git.

--------------------------------------------------------------------------------

## Technical Plan (Architecture)

The NexValens Phase 1 GTM Operating System separates **sovereign commercial state**, **minimal public intake**, **isolated outbound email transport**, **local AI-assisted research**, and **client diagnostic delivery** into strict trust zones. TwentyCRM is the sole canonical system of record. All other components either feed TwentyCRM through idempotent, overwrite-protected interfaces or operate completely air-gapped from it.

### 1. System Topology & Trust Boundaries

```mermaid
flowchart TB
    subgraph PUBLIC["Public Internet"]
        web["nexvalens.com (Simulators + /diagnostic)"]
        mail_ext["Prospect Gateways (M365 / Proofpoint / Mimecast / Google)"]
        hc["External Monitors (UptimeRobot + Healthchecks.io)"]
    end

    subgraph MAIL["Email Transport Plane (Isolated Domains)"]
        sec_mail["2 Secondary Lookalike Domains (EU/CH Hosted: Infomaniak / Mailbox.org)"]
        prim_mail["nexvalens.com Warm + mail.nexvalens.com EU Relay"]
        deliv_mail["delivery@nexvalens.com (Air-Gapped from CRM)"]
    end

    subgraph TR_VPS["Türkiye-Resident 16 GB VPS (Single Docker Host)"]
        subgraph INGRESS["Minimal Public Ingress (Port 443)"]
            caddy["Caddy Reverse Proxy (TLS + Rate Limit + JSON Size Cap)"]
            calcom["Cal.com Container (Pinned Digest, book.nexvalens.com)"]
        end

        subgraph PRIV_NET["Private Mesh Only (WireGuard / Tailscale - Zero Public Admin)"]
            twenty["TwentyCRM (server + worker, Pinned Digest)"]
            n8n["n8n (<=3 Workflows + Global Error DLQ, Deferred to W2-4)"]
            pg["PostgreSQL 16 (twenty_db, calcom_db, n8n_db)"]
            redis["Redis 7 (TwentyCRM Queue/Cache)"]
        end
    end

    subgraph BACKUP["Türkiye-Resident Off-Box Storage"]
        obj["Encrypted Nightly pg_dump (age / restic)"]
    end

    subgraph LOCAL["Operator Workstation (Local On-Demand)"]
        scraper["Public Company Signal Scripts (Firecrawl / Playwright - Zero PII)"]
        cc["Claude Code Workbench"]
        asgard_loc["Local NexValens ASGard Proxy (Fail-Closed PII Redaction)"]
        llm_api["External LLM API"]
    end

    subgraph DELIVERY["Isolated Client Delivery Workspaces (Air-Gapped)"]
        diag_ws["Per-Client Tier 1 Harness & Tier 2 VPC Deployment"]
    end

    web -- "POST /api/sim-event (Same-Origin)" --> caddy
    web -- "Embeds / Links to book.nexvalens.com" --> caddy
    caddy -- "Proxy /webhook/v1/simulator-event" --> n8n
    caddy -- "Proxy /book" --> calcom
    calcom -- "BOOKING_CREATED Webhook (Internal)" --> n8n
    n8n -- "Idempotent Upsert + Canary" --> twenty
    twenty --> pg
    calcom --> pg
    n8n --> pg
    twenty --> redis
    pg -- "03:00 UTC Encrypted Dump" --> obj
    hc -- "5m HTTP/SSL + Daily Canary" --> caddy
    n8n -- "Canary + Backup Heartbeat" --> hc
    sec_mail -- "Cold 1:1 Plain-Text (<=25/day)" --> mail_ext
    prim_mail -- "Warm 1:1 + Transactional" --> mail_ext
    scraper --> cc
    cc --> asgard_loc
    asgard_loc -- "Redacted Prompts Only" --> llm_api
    deliv_mail -. "Never Synced to CRM" .- diag_ws
```

### 2. Türkiye-Resident VPS Host, Container Limits & Network Controls

Because commercial prospect records for Türkiye fall under KVKK (Law No. 6698), the entire self-hosted GTM stack runs on a **Türkiye-resident VPS** provisioned at **16 GB RAM / 4–6 vCPU / 160 GB NVMe** (excluded from the ~€100/month GTM add-on budget). Hosting Cal.com alongside TwentyCRM and n8n requires 16 GB RAM to prevent silent Linux OOM kills (`Exit 137`) on worker containers.

*   **Zero Public Admin Surface:** Host firewall (`ufw`/`nftables`) allows only UDP WireGuard/Tailscale, TCP 80 (ACME challenge), and TCP 443 (Caddy). TwentyCRM (`crm.internal`), n8n UI (`n8n.internal`), PostgreSQL, Redis, and SSH bind exclusively to the private WireGuard/Tailscale interface.
*   **Same-Origin Edge Rewrite (`nexvalens.com` -> Türkiye VPS):** Because `nexvalens.com` is hosted externally, its edge/origin proxy (Cloudflare/reverse-proxy) forwards `POST /api/sim-event` to Caddy on the Türkiye VPS and enforces `20 req/min/IP` edge rate limiting, keeping browser requests same-origin.
*   **Pinned Containers, `NODE_OPTIONS` & `zram` Safety Valve (`docker-compose.yml`):** Every image uses an exact pinned version tag or SHA256 digest (never `:latest`, no Watchtower auto-updates). Docker daemon logging is capped globally (`max-size: 10m`, `max-file: 3`). Node.js containers (`twenty-server`, `twenty-worker`, `calcom`) set explicit `NODE_OPTIONS="--max-old-space-size=..."` below each `mem_limit`, paired with `1–2 GB` `zram`/encrypted swap on the 16 GB host to prevent `Exit 137` OOM kills.
*   **PostgreSQL Role & Connection Isolation:** `twenty_db`, `calcom_db`, and `n8n_db` use separate `NOSUPERUSER` roles (`twenty_user`, `calcom_user`, `n8n_user`), `REVOKE ALL ON DATABASE ... FROM PUBLIC`, and per-role `CONNECTION LIMIT` settings.

| Container | Purpose | Network Exposure | Memory Limit (`mem_limit`) |
| :--- | :--- | :--- | :--- |
| `caddy` | TLS termination, rate limiting (`20 req/min/IP`), 64 KB body cap, `/api/sim-event` & `book.nexvalens.com` routing | Public 80/443 + Private | 256 MB |
| `postgres` | PostgreSQL 16 hosting 3 logically isolated databases: `twenty_db`, `calcom_db`, `n8n_db` (with `dead_letter_events`) | Internal Docker network only | 4 GB |
| `redis` | Queue and cache for TwentyCRM | Internal Docker network only | 512 MB |
| `twenty-server` | Canonical CRM UI, GraphQL, and REST API | WireGuard/Tailscale only | 2.5 GB |
| `twenty-worker` | TwentyCRM async jobs and index tasks | Internal Docker network only | 1.5 GB |
| `calcom` | Self-hosted sovereign `/diagnostic` scheduling (`book.nexvalens.com`) | Public via Caddy | 2.5 GB |
| `n8n` | Deferred to Week 2–4; hard-capped at `<=3` deterministic workflows + 1 global Error Workflow | Webhook path via Caddy; UI WireGuard-only | 2 GB |

### 3. Canonical Data Model (Frozen Day-1 TwentyCRM Schema)

To avoid TwentyCRM schema-migration cliffs across upgrades, **custom objects are banned in Phase 1**. All GTM, compliance, multi-currency, and future Phase 2/3 partner fields are added strictly as pinned custom fields on TwentyCRM's three standard objects (`Company`, `Person`, `Opportunity`) on Day 2 before the first CSV import. Field API names and enum keys are append-only (never renamed or deleted; obsolete keys are prefixed `deprecated_`).

#### 3.1 `Company` Standard Object Extensions
*   `company_type` (`enum`): `prospect` | `partner` *(dormant in M1–M4)*
*   `phase_cohort` (`enum`): `Phase1_TR_MidMarket` | `Phase1_Displaced_SaaS` | `Phase1_TR_Bank_Seed` | `Phase2_GCC` | `Phase3_EU`
*   `sim_token` (`string`, unique): Opaque non-PII short code (e.g., `s_tr014`) mapping unlisted simulator links (`nexvalens.com/s/<token>`) back to the account with zero PII in URLs or access logs.
*   `penetration_stage` (`enum`, mutually exclusive): `0_Unworked` | `1_Researched` | `2_Outreach_Active` | `3_Single_Thread` | `4_Multi_Thread_Demo` | `5_Tier1_Won`
*   `first_touch_source` (`enum`, write-once): `CoFounder_Intro` | `Direct_Cold` | `Config_Diff` | `Organic_Sim` | `Referral`
*   `jurisdiction_country` (`string`, ISO-3166 alpha-2): `TR`, `SA`, `AE`, `DE`, `NL`, etc.
*   `workweek_profile` (`enum`): `MON_FRI` | `SUN_THU` *(read by n8n reminders from Day 1 so Phase 2 GCC alerts never fire on Fridays)*
*   `target_frameworks` (`multi-select`): `KVKK`, `BDDK`, `ISO_42001`, `EU_AI_ACT_ANNEX_III`, `GDPR`, `SAMA_CSF`, `NCA_ECC`
*   `cto_touched`, `ciso_touched`, `dpo_touched` (`boolean`): Low-tax multi-threading flags.
*   `partner_archetype`, `partner_owner` (`string`, dormant until Phase 2).

#### 3.2 `Person` Standard Object Extensions
*   `buying_role` (`enum`): `CTO_HEAD_AI` | `CISO_SEC` | `DPO_COMPLIANCE` | `PROCUREMENT_LEGAL` | `EXEC_SPONSOR` | `REFERRAL_CONTACT` | `OTHER`
*   `email_status` (`enum`): `Unverified` | `Verified` | `Bounced` | `Opted_Out` *(cold sending requires `Verified`)*
*   `data_regime` (`enum`, required): `KVKK` | `KSA_PDPL` | `UAE_PDPL` | `EU_GDPR` | `EU_DE_UWG` | `OTHER`
*   `lawful_basis` (`enum`, required): `warm_intro` | `inbound_simulator` | `legitimate_interest` | `explicit_opt_in` | `referral`
*   `contact_consent_status` (`enum`, required): `active` | `unsubscribed` | `do_not_contact` | `erasure_requested`
*   `source_provenance` (`string`, required): Exact public company source URL or referring co-founder name (supports KVKK Art. 10 / GDPR Art. 14 disclosures).
*   `notice_sent_at`, `captured_at` (`timestamp`).

#### 3.3 `Opportunity` Standard Object Extensions (Multi-Tier Parent/Child Model)
Tier 1, Tier 2, Tier 3, and Tier 2.5 are **separate linked Opportunities**, never stages on one Opportunity. Sales stages remain tier-agnostic across all phases: `Target -> Engaged -> Triage Booked -> Multi-Persona Scope -> Proposal/SOW -> Legal/Procurement -> Closed Won / Closed Lost`.
*   `offer_tier` (`enum`, required): `tier_1_diagnostic` | `tier_2_asgard` | `tier_2_5_advisory` | `tier_3_retainer`
*   `parent_opportunity_id` (`string`): UUID of the originating `tier_1_diagnostic` Opportunity.
*   `contract_amount` (`numeric`) + `contract_currency` (`enum`): `EUR` | `TRY` | `USD` | `SAR` | `AED` *(supports TR Decree No. 32 TRY invoicing and GCC USD/SAR/AED POs)*
*   `reporting_amount_eur` (`numeric`) + `fx_rate_snapshot` (`numeric`) + `fx_rate_date` (`date`): Frozen at deal creation/close so historical EUR pipeline totals never drift on live FX rates.
*   `personas_engaged_count` (`integer`): Hard gate (`>=1` for Stage 1 Triage, `>=2` for Stage 2 Scoping).
*   `tier1_delivered_at` (`timestamp`), `tier2_credit_expires_at` (`timestamp`, set to `+45` or `+60` days), `tier2_credit_amount_eur` (`numeric`).
*   Dormant Phase 2 partner governance fields: `partner_company_id`, `deal_lock_stage` (`provisional_21d` | `confirmed_90d` | `expired`), `deal_lock_expires_at`, `partner_margin_pct`.

#### 3.4 Idempotency, Overwrite Protection & Monotonic Suppression Contract
1.  Every automated upsert keys strictly on normalized `Company.domain` or lowercase `Person.email` and deduplicates webhook writes via an `event_id` cache in `n8n_db`.
2.  Automated jobs **never overwrite non-empty human-curated fields** (`notes`, `first_touch_source`, `penetration_stage`, `buying_role`).
3.  **Monotonic Suppression Latch:** Once `Person.contact_consent_status` transitions to `unsubscribed`, `do_not_contact`, or `erasure_requested` (or `email_status` transitions to `Bounced`), no script, CSV import, or n8n workflow may revert that record to `active`.

### 4. Deferred & Hard-Capped n8n Automation Plane (`<=3` Workflows)

n8n is **not deployed in Week 1**. During Week 1 (until `wf-01-intake` is live), `/diagnostic` operates in `mailto:diagnostic@nexvalens.com` fallback mode and simulator events are not ingested into TwentyCRM. In Week 2–4 (after Gate 0), n8n launches with `EXECUTIONS_DATA_SAVE_ON_SUCCESS=none` and `EXECUTIONS_DATA_MAX_AGE=168` (7-day purge of failed runs; `n8n_db.dead_letter_events` also enforces a 30-day TTL), nightly Git workflow exports (`n8n export:workflow --all` -> private `gtm-infra` repo), and a hard cap of **3 business workflows + 1 global Error Workflow**:

| Workflow ID | Trigger & Contract | Deterministic Actions | Failure Handling |
| :--- | :--- | :--- | :--- |
| `wf-01-intake` | `POST /webhook/v1/simulator-event` (via Caddy same-origin proxy) AND Cal.com `BOOKING_CREATED` webhook | Verify Turnstile/HMAC `X-Webhook-Signature` (`WEBHOOK_SIGNING_SECRET` / `CALCOM_WEBHOOK_SECRET`), validate JSON schema + honeypot + `event_id` dedup; ignore `?internal=1` runs; upsert `Company` (by 128-bit random `sim_token` or domain), `Person` (work email), and `Opportunity` (keyed on `(company_id, offer_tier)` for open deals to prevent concurrent duplicate creation); send 4-line Telegram alert to Jawad. | On any non-200 or TwentyCRM error, trigger `wf-00-error-dlq`. Frontend shows synchronous `mailto:diagnostic@nexvalens.com` fallback. |
| `wf-02-credit-alerts` | Daily 08:00 UTC cron | Query `tier_1_diagnostic` Opportunities with non-null `tier1_delivered_at`; respect `Company.workweek_profile` (`MON_FRI` vs. `SUN_THU`); fire internal Telegram reminders at Day 14, Day 30, and Day 45 before `tier2_credit_expires_at`. Never auto-emails prospects. | Log error to `wf-00-error-dlq` + Telegram alert. |
| `wf-03-friday-kpi` | Friday 15:00 TRT cron | Query TwentyCRM saved views and aggregate non-PII simulator counters; send one plain-text Telegram digest with the **4 Low-N Execution Counters**: (1) Weekly Triage & `>=2`-persona Scoping calls held, (2) Phase-1 Active Account Funnel counts, (3) Normalized-EUR Tier 1 pipeline + paid count + median days to kickoff + stale `>14d` deals, (4) Credit-Window Conversion Ledger. | Log error to `wf-00-error-dlq`; operator reads the 3 saved TwentyCRM views manually. |
| `wf-00-error-dlq` | Attached as global Error Workflow to `wf-01..03` | Persist raw payload, timestamp, workflow name, node name, and HTTP status into `n8n_db.dead_letter_events` (zero dropped leads; 30-day TTL); send 4-line Telegram alert (`Workflow | Node | HTTP Code | Execution Link`). | Host cron checks Postgres/Docker health every 15m. |

**Kill-Switch Independence:** If n8n breaks mid-week or ops load breaches `2 hours/week`, Jawad runs `docker compose -f infra/docker-compose.yml stop n8n`. TwentyCRM remains fully operational for manual selling, Cal.com continues confirming bookings via email, and `/diagnostic` fails over cleanly to `mailto:` until repaired during the Friday ops block (note: `wf-00-error-dlq` pauses while `n8n` is stopped).

### 5. Email Architecture & Deliverability Isolation

Email storage sovereignty is separated from outbound transport reliability across three isolated mail zones:

1.  **Primary Corporate Domain (`nexvalens.com`) — Warm & Transactional Only:**
    *   Strict SPF, DKIM, DMARC (`p=reject`), MTA-STS, and TLS-RPT.
    *   Used strictly for warm 1:1 co-founder intros, active discovery threads, Tier 1/2 proposals, NDAs, and invoices. Zero cold outreach ever leaves `nexvalens.com`.
    *   Transactional alerts (Cal.com booking confirmations, simulator PDF delivery) send from subdomain `mail.nexvalens.com` via a starter EU transactional SMTP relay (e.g., Scaleway TEM, €0–€15/month; strictly no cold outreach, complying with relay ToS).
2.  **Isolated Delivery Mailbox (`delivery@nexvalens.com`) — Air-Gapped:**
    *   Never connected to TwentyCRM inbox sync or n8n. All client NDAs, staging endpoints, synthetic schemas, and red-team reports pass exclusively through `delivery@nexvalens.com` and per-client sovereign workspaces.
3.  **Two Secondary Lookalike Domains — EU/Swiss Sovereign Cold Mailboxes:**
    *   Registered on **Day 1** (14–21 day warmup): Domain A dedicated to Turkish mid-market / sovereign seeding; Domain B dedicated to displaced mid-market SaaS (Promptfoo / LLM Guard). Both set 301 redirects to `nexvalens.com`.
    *   Hosted on **EU/Swiss privacy-first business mailboxes** (e.g., Infomaniak or Mailbox.org, 3–4 mailboxes total, ~€15–€25/month).
    *   **Hard Sending Guardrails:** Plain text only; `<=15–25 emails/day/mailbox` (including follow-ups); **zero open-tracking pixels, zero click-tracking link rewrites, and zero live attack-simulator URLs or phishing-trigger vocabulary in cold Touch 1** (simulator links are sent only after an initial reply or warm intro); all cold emails verified via pre-send email verification credits (`<2%` hard bounce cap); TwentyCRM BCC dropbox used only for active replies; DMARC `rua=` pointed to Cloudflare DMARC Management or Postmark Free Weekly Digest; 5-minute Friday seed-inbox test against M365 and Gmail to detect silent Proofpoint/Defender quarantine early.

### 6. Tokenized Simulator UX & Sovereign `/diagnostic` Booking Flow

*   **Threat-First Entry & Per-Account Unlisted Sandboxes:** Consolidate simulator entry on `nexvalens.com` into 3 buyer-language flows: (1) *Block unauthorized SQL/MCP tool execution* (ASGard runtime + signed log), (2) *Red-team an LLM/RAG endpoint* (self-hosted Promptfoo/LLM Guard alternative), and (3) *Inspect tamper-evident ISO 42001 / KVKK / EU AI Act Art. 12 & 14 audit evidence*. Maintain 4 reusable vertical JSON templates (TR Banking SQL/MCP, Multi-Tenant SaaS RAG, FinTech/Health Agent, Promptfoo/LLM Guard Diff) so local Claude Code generates unlisted per-account sandbox URLs (`nexvalens.com/s/<opaque-token>`) in ~3 minutes with 21-day expiry.
*   **Same-Origin Proxy & Abuse Caps:** Frontend posts non-PII events to `https://nexvalens.com/api/sim-event` (edge-rewritten to Caddy -> `wf-01-intake`), eliminating CORS and corporate proxy/ad-blocker drops. Protect browser `/api/sim-event` calls and live model inference behind Cloudflare Turnstile, `20 req/min/IP` edge rate limiting, and a hard `$25/day` spend ceiling. Enforce **zero third-party cookies, zero reverse-IP trackers, and zero retention of user-pasted prompts** (with an explicit non-production/non-PII banner).
*   **Stateful Cal.com Handoff:** After `>=2` simulator attack runs, show a non-blocking bottom bar:
    *   *Primary CTA:* `Scope a 10-Day VPC Diagnostic ->` navigates to `nexvalens.com/diagnostic?scenarios=sql,mcp&framework=iso42001&ref=<sim_token>` embedding self-hosted **Cal.com** (`book.nexvalens.com`) with query params pre-filling scenario metadata, an above-the-fold sovereignty trust strip (`100% On-Prem / Client VPC · Zero Prompt Egress · 10-Day Fixed Scope`), a 1-click Mutual NDA PDF link, max 3 required inputs (work email, role, trigger), and an optional colleague email input. If Cal.com or `/api/sim-event` fails, the page renders a synchronous `mailto:diagnostic@nexvalens.com` fallback with pre-filled subject/body.
    *   *Secondary CTA:* `Download Redacted Blast-Radius Report + Sample JSON Audit Log` (work email only, explicit notice: *"One-time delivery. No drip sequence."*).

### 7. Local AI Workbench (Claude Code + Local ASGard Proxy + Public Signal Research)

*   **Fail-Closed Local ASGard Proxy:** Local Claude Code routes all outbound LLM API calls through a local **NexValens ASGard** instance configured with PII redaction (`email`, `phone`, `person_name`, Turkish National ID [`tckn`], `iban`, client secrets) and action/tool-call logging. If the local ASGard proxy is down, Claude Code fails closed rather than sending unredacted payloads to external LLM APIs. Session logs double as live dogfooding proof during CISO/DPO demos. *Week-1 Fallback:* If Anthropic SSE streaming compatibility in local ASGard is not resolved by end of Week 1, temporarily pause Claude Code GTM drafting and run manual company research until resolved.
*   **Public Company-Only Signal Pipeline:** Public company-signal research (Firecrawl Hobby at `$16/month` or local Python Playwright/`trafilatura`) runs exclusively on Friday during the 60-minute weekly batch against **public company artifacts** (GitHub repos referencing `promptfooconfig.yaml` or `llm-guard`, engineering blogs, job postings mentioning AI/ISO 42001/MCP, public regulatory filings). Automated scraping of LinkedIn profiles or personal emails is banned. Decision-maker contacts are curated manually with source URLs stored in `Person.source_provenance`.
*   **Promptfoo / LLM Guard 48-Hour Config-Diff CLI:** A lightweight local adapter reads a prospect's voluntarily supplied `promptfooconfig.yaml` or LLM Guard scanner list, runs it through the Model Validation Platform against synthetic SQL/MCP/indirect-injection probes, and outputs a 1-page **Runtime Blind-Spot Diff** used as the code-first wedge for the 35–150 displaced mid-market SaaS track.

### 8. Commercial Execution System & Delivery Coupling

*   **Dual-Track Sequenced Motion:**
    *   *Weeks 1–3 (Warm Sprint):* Execute Monday 08:30 **Co-Founder Warm Intro Briefs** (3–5 pre-verified 1st-degree targets per co-founder, zero search burden, 15-min technical walkthrough / 2026 AI SQL/MCP benchmark goal, copy-paste double opt-in, `SENT | WEAK TIE | NOT NOW` reply, Friday 3-line loop closure) targeting 20–35 warm intros to sign Diagnostics #1–#2 by **Week 5–6**.
    *   *Weeks 4–16 (Cold Dual-Track):* Once secondary domains pass Gate 1 (`>90%` seed placement), run Track 1 (fast-moving TR fintech/mid-market AI builders) and Track 2 (displaced Promptfoo/LLM Guard SaaS via 48-hour config-diff wedge) across ~150–200 verified accounts, while seeding slow TR Tier-1 banks for M3–M6 conversion.
*   **Two-Stage Multi-Threading & Zero-Access Automated Harness:**
    *   *Stage 1 (15m Single-Persona Proof & Triage):* Meet 1 qualified champion (active staging/prod agent with tool/DB access + Director/VP/C-level or warm intro); walk through 1 role-matched scenario; deliver a 1-page **CISO/Compliance Exposure Memo + 90-second clip** the same day.
    *   *Stage 2 (30m Multi-Persona Scoping, `>=2` Personas Enforced Here):* Scope a zero-access Tier 1 Diagnostic (synthetic staging or sanitized DDL/MCP schemas—zero prod access, zero live PII).
    *   *Delivery Coupling (`>=80%` Engineering Co-Founders, `WIP <= 1` Active Execution / `WIP <= 2` Total With Pre-Kickoff Prep):* Engineering runs the automated Model Validation harness inside an isolated client workspace while Jawad holds a fixed `09:00–10:30` daily commercial floor. Every Tier 1 outputs: (a) Blast-Radius compliance report, (b) **pre-verified executable ASGard Policy Pack** rolling into **Weeks 1–2 Shadow/Observe Mode** on Tier 2 with a **45–60 day** 50% credit window, and (c) one anonymized exploit brief driving next week's 1–2x/week native LinkedIn post.

### 9. External Observability, Encrypted Backups & Phase 2/3 Forward Contracts

*   **Zero Self-Hosted Monitoring Bloat:** No Prometheus, Grafana, or Elasticsearch/Logstash/Kibana (ELK). Four lightweight checks feed one Telegram ops channel:
    1.  *UptimeRobot / Better Stack (5-min external):* HTTP 200 + SSL expiry `<=14 days` on `nexvalens.com`, `book.nexvalens.com`, and `/api/sim-event`.
    2.  *Daily Synthetic End-to-End Canary (GitHub Actions -> Healthchecks.io #1):* POSTs a signed synthetic `{"canary": true}` payload to `nexvalens.com/api/sim-event` -> `wf-01-intake` -> updates `System Canary` Company record in TwentyCRM -> pings Healthchecks.io #1 (proves TLS + Caddy + n8n + TwentyCRM API token + Postgres writeability daily).
    3.  *Nightly Encrypted Off-Box Backup (03:00 UTC Host Cron -> Healthchecks.io #2):* Runs logical `pg_dump -Fc` on `twenty_db`, `calcom_db`, and `n8n_db` + backs up `.env`/`docker-compose.yml` -> encrypts with `age`/`restic` -> pushes to Türkiye-resident off-box object storage -> asserts dump size `>50 KB` -> pings Healthchecks.io #2. Monthly 5-minute restore drill verifies `SELECT count(*) FROM core.workspace` (and dynamic `workspace_*.company` count) inside a throwaway Postgres container.
    4.  *15-Minute Host Watchdog Cron:* Alerts Telegram only if disk `>80%`, OOM events occur, or any container exits/restarts.
*   **Forward Contracts for Metric-Gated Phase 2 (GCC) & Phase 3 (EU):**
    *   *Future Listmonk Unlock (only if `>200` opted-in contacts & ops `<=1.5 hrs/wk`):* Key on immutable `twenty_person_id` UUID, one-way push from TwentyCRM filtered by `contact_consent_status == active`, isolated subdomain `briefings.nexvalens.com`, monotonic suppression write-back on unsubscribe/bounce.
    *   *Future Partner Portal Unlock (only if `>=5` active partners & `>=3` deal regs/mo):* Read-filtered non-PII projection + operator-approved intake queue checking TwentyCRM for House Accounts and 90-day direct overlap before writing 2-stage milestone locks (`provisional_21d` -> `confirmed_90d` on verified `>=2`-persona demo).
    *   *Future EU Gate (Phase 3):* Tested `<15-minute` GDPR Art. 17 erasure script across TwentyCRM + Cal.com + relay logs + 7-day n8n purge, and country filter blocking cold outreach to `DE`/`AT` (`EU_DE_UWG`) unless `lawful_basis` is `explicit_opt_in` or `warm_intro`.

--------------------------------------------------------------------------------

## Alternatives Considered

### Alternative 1: Original 7+ Self-Hosted Tool Stack (TwentyCRM, n8n, OpenGTM, Firecrawl, Mautic, Chatwoot, Postiz, Claude Code Agents)

*   **Pros**: Maps one dedicated self-hosted application to every GTM function (CRM, orchestration, signal enrichment, marketing nurture, live chat, social scheduling) with full feature parity to enterprise SaaS suites.
*   **Cons**: Requires 16–32 GB RAM and 8–15 hours/week of container patching, database upgrades, OAuth token renewal, and webhook debugging; fragments canonical contact and opt-out state across multiple databases for `<1,000` leads; creates a wide public attack surface for a security vendor.
*   **Reason for Rejection**: Rejected by author: violates the `<=2 hours/week` solo-operator infrastructure cap and introduces split-brain opt-out and security risk before any pipeline exists.

### Alternative 2: Zero-Server Local Sovereign Core (Encrypted Git/Markdown + SQLite, Deferring TwentyCRM & n8n)

*   **Pros**: Reduces infrastructure overhead to `<15 minutes/week`, removes all always-on server attack surface in Months 1–4, avoids TwentyCRM schema-upgrade risk, and allows Claude Code to read and edit pipeline files directly.
*   **Cons**: Provides no shared relational CRM web UI, no native webhook ingestion layer for Cal.com and simulator events, and requires a full data migration into TwentyCRM when multi-user selling or Phase 2 GCC workflows begin.
*   **Reason for Rejection**: Rejected by author: author chose pinned TwentyCRM behind WireGuard plus deferred/capped n8n on a Türkiye-resident VPS so the canonical multi-currency and compliance data model is established from Week 1 without a Month 5 CRM migration.

### Alternative 3: Mautic (Self-Hosted Marketing Automation & Lead Scoring)

*   **Pros**: Supports automated multi-step email nurturing, page-visit scoring, and segment rules under self-hosted control.
*   **Cons**: Heavy PHP, cron, queue, and bounce-handling maintenance burden for `<1,000` leads; automated drip campaigns perform poorly with enterprise CISOs and CTOs; introduces KVKK and GDPR consent-tracking liability.
*   **Reason for Rejection**: Rejected by author: disproportionate maintenance overhead and compliance exposure for `<1,000` contacts; lightweight list delivery via Listmonk is deferred behind a `>200` opted-in subscriber gate in Phase 2+.

### Alternative 4: Chatwoot (Self-Hosted Live Chat Alongside Simulators)

*   **Pros**: Captures anonymous simulator visitors in real time after `>=2` attack runs without requiring a separate booking page.
*   **Cons**: Requires live staffing a solo operator cannot maintain during 4+ hours/day of calls and outreach; unanswered live chat lowers buyer trust; adds a Rails, PostgreSQL, and Redis maintenance stack.
*   **Reason for Rejection**: Rejected by author: replaced with tokenized per-account sandboxes and a non-blocking in-simulator bottom bar linking into self-hosted Cal.com on `/diagnostic`.

### Alternative 5: Postiz (Self-Hosted Social Scheduler) & Paid LinkedIn Thought Leader Ads

*   **Pros**: Automates LinkedIn post queuing and accelerates brand impressions inside the Top 100 Named Accounts.
*   **Cons**: Postiz adds another Docker stack and LinkedIn OAuth token lifecycle just to schedule 1–2 posts/week when LinkedIn's native scheduler already exists; paid Thought Leader Ads violate the near-zero Phase 1 ad spend constraint and hit LinkedIn's ~300-member minimum audience floor and ad fatigue across 100 accounts.
*   **Reason for Rejection**: Rejected by author: unnecessary operational surface for 1–2 weekly posts and incompatible with the near-zero Phase 1 ad budget.

### Alternative 6: Always-On OpenGTM & Continuous Firecrawl PII / LinkedIn Scraping

*   **Pros**: Automates account discovery, hiring-signal alerts, and contact list assembly continuously in the background.
*   **Cons**: Automated LinkedIn scraping violates LinkedIn's User Agreement (putting the founder's primary organic channel at ban risk) and breaches Turkish KVKK scraping enforcement precedent; enterprise WAFs (Cloudflare, Akamai, Imperva) break unattended Playwright scrapers continuously.
*   **Reason for Rejection**: Rejected by author: restricted signal research to weekly public company-only batches (GitHub repos, engineering blogs, public job posts, regulatory filings) with manual decision-maker curation and pre-send email verification.

### Alternative 7: Self-Hosted Cold SMTP (Postfix / Mailcow / Stalwart) or Primary-Domain Cold Email (`nexvalens.com`)

*   **Pros**: Self-hosted SMTP keeps outbound mail servers under direct host control; primary-domain sending avoids buying lookalike domains and waiting 14–21 days for warmup.
*   **Cons**: Cloud VPS IP ranges are frequently pre-listed on Spamhaus and Microsoft SNDS, and `<30 emails/day` cannot establish dedicated IP reputation against Proofpoint, Mimecast, and Microsoft Defender (which return `250 OK` while silently quarantining mail); cold complaints on `nexvalens.com` poison active Tier 1 proposals, NDAs, and transactional alerts; SMTP transport is still processed by recipient Microsoft/Google gateways regardless of sender host.
*   **Reason for Rejection**: Rejected by author: separated data-at-rest sovereignty (Türkiye VPS) from outbound transport using two isolated lookalike domains warmed for 14–21 days while locking `nexvalens.com` strictly to warm and transactional traffic.

### Alternative 8: EU-Tenant M365 / Google Workspace or Local Türkiye Mail Hosting for Secondary Cold Domains

*   **Pros**: EU-tenant M365/Google provides the highest baseline corporate IP trust; local Türkiye corporate mail keeps outbound email storage physically inside Türkiye.
*   **Cons**: M365/Google introduces US-parented mail infrastructure (CLOUD Act / DPO optics concerns for sovereign enterprise prospects); local Türkiye commercial mail providers frequently share IP pools with weaker global reputation against international Microsoft Defender and Google filters used by displaced mid-market SaaS targets.
*   **Reason for Rejection**: Rejected by author: selected EU/Swiss privacy-first hosted mailboxes (Infomaniak / Mailbox.org) verified against Gate 1 M365 and Google seed-inbox placement checks (`>90%`) and strict plain-text 1:1 volume limits.

### Alternative 9: Static HTML Intake Form + Manual CalDAV Invite or Custom CalDAV Slot Picker (Instead of Self-Hosted Cal.com)

*   **Pros**: Static HTML form adds zero containers and zero RAM load; a custom CalDAV endpoint avoids running Cal.com's Next.js stack.
*   **Cons**: Static intake requires a manual email round-trip before confirming a meeting time, increasing buyer drop-off after simulator runs; building a custom CalDAV slot picker risks 4–8 hours of Week 1–2 timezone/DST debugging.
*   **Reason for Rejection**: Rejected by author: chose pinned self-hosted Cal.com (`book.nexvalens.com`) on a 16 GB Türkiye VPS with explicit container `mem_limit` caps and a synchronous `mailto:` degradation path.

### Alternative 10: Local Python Pseudonymization CLI Wrapper (Instead of Local NexValens ASGard Proxy)

*   **Pros**: Fast to implement (~1–2 hours), low runtime overhead, and zero HTTP/SSE streaming compatibility risk with Claude Code.
*   **Cons**: Regex and dictionary substitutions miss unstructured sensitive context in free-text notes and forfeit the chance to dogfood NexValens's own runtime guardrail product.
*   **Reason for Rejection**: Rejected by author: chose fail-closed local **NexValens ASGard** proxying in front of Claude Code to enforce semantic/tool-call redaction and generate live demo audit proof.

### Alternative 11: Formal Phase 1 Partner Channel (60% Pipeline Target, Passive 90-Day Deal Locks, 15–30% Tier 1 Margin)

*   **Pros**: Promises channel leverage through ISO 42001 consultancies, privacy law firms, and GCC sovereign integrators without scaling direct headcount.
*   **Cons**: 15–30% of a €4k–€6k TR diagnostic pays only €600–€1,800—insufficient for credible consultancies to risk banking client trust before NexValens has 2–3 direct case studies; passive 90-day locks let partners squat on NexValens's own Top 100 accounts; stacking commissions onto the 50% Tier 1->2 credit compresses net cash margin.
*   **Reason for Rejection**: Rejected by author: deferred formal partner recruitment and partner deal-registration portals to Month 5+; organic third-party intros in Months 1–4 use a 1-page 10–15% cash-on-collection referral note only.

### Alternative 12: Calendar-Triggered Regional Rollout, Single-Opportunity CRM Stages & Weekly Percentage KPIs

*   **Pros**: Simple linear timeline (M4 GCC, M8 EU), fewer CRM records (one Opportunity per account), and familiar executive percentage metrics (`Simulator-to-Demo %`, `Tier 1->2 >=60%`).
*   **Cons**: Calendar triggers push GCC launch directly into Month 4's peak diagnostic/Tier 2 delivery crunch and risk entering EU without GDPR Art. 17 erasure or German UWG §7 cold-email gating; single-opportunity stages corrupt Tier 1->2 velocity and credit expiration tracking; weekly percentages are statistically meaningless at `N=1–15`.
*   **Reason for Rejection**: Rejected by author: replaced with metric-gated regional transitions (Gates 0–3), parent/child Opportunities, and 4 low-N raw execution counters.

--------------------------------------------------------------------------------

## Non-Functional Requirements

*   **Security & Privacy:**
    *   *Network Isolation:* Zero public exposure for TwentyCRM, n8n UI, PostgreSQL, Redis, or SSH (WireGuard/Tailscale mesh only). Public ingress restricted strictly to Caddy TLS on port 443 serving `/api/sim-event` (`20 req/min/IP`, `64 KB` max body) and `book.nexvalens.com`.
    *   *Commercial vs. Delivery Air-Gap:* `delivery@nexvalens.com`, client NDAs, staging endpoints, prompts, and Tier 1/2 artifacts never enter TwentyCRM, Cal.com, n8n, or external LLM APIs.
    *   *KVKK / GDPR / PDPL Hygiene:* Turkish commercial CRM data resides physically on the Türkiye-resident VPS; `n8n` discards successful execution payloads (`EXECUTIONS_DATA_SAVE_ON_SUCCESS=none`) and purges failed runs after 7 days; public simulators store zero user-pasted prompts and drop zero third-party cookies; local Claude Code fails closed if the local ASGard PII-redaction proxy is unavailable.
    *   *Secrets & Backups:* All credentials stored in root-owned `.env` files excluded from Git; nightly logical `pg_dump -Fc` backups encrypted client-side via `age`/`restic` before upload to Türkiye-resident off-box storage.
*   **Performance, Quotas & Resource Footprint:**
    *   *VPS Headroom:* Single Türkiye-resident host sized at `16 GB RAM / 4–6 vCPU / 160 GB NVMe` with explicit Docker `mem_limit` caps summing to `13.25 GB` (leaving `~2.75 GB` headroom for host OS and dump buffers) and Docker JSON log rotation (`10m x 3`).
    *   *Simulator & LLM Abuse Ceilings:* Cloudflare Turnstile + `20 req/min/IP` rate limit + hard `\$25/day` LLM API spend ceiling on any live simulator inference endpoint.
    *   *Outbound Sending Quotas:* Hard cap of `<=15–25 emails/day/mailbox` across the 2 warmed secondary domains, `<2%` hard bounce threshold, and `>90%` M365/Google seed inbox placement verified at Gate 1 and every Friday.
*   **Rollout, Maintainability & Rollback:**
    *   *Maintenance Ceiling:* Ongoing weekly infra operations capped at `<=2 hours/week`. If infra ops breaches `2 hours/week` for two consecutive weeks, freeze automation changes and stop `n8n` until root cause is resolved.
    *   *Safe Upgrades:* All Docker images pinned to exact digests/tags; upgrades execute only during a monthly 30-minute window after taking and verifying a `pg_dump` restore in a throwaway Postgres container.
    *   *Workflow Versioning & Rollback:* Every n8n edit duplicates `v1 -> v2`, tests against a synthetic `TestCorp` record, and retains `v1` inactive for 7 days; nightly Git export enables instant rollback via `git checkout <tag>` + `n8n import:workflow`.
    *   *Kill-Switch Independence:* Stopping `n8n` (`docker compose stop n8n`) never interrupts TwentyCRM manual selling or Cal.com email booking confirmations; stopping `calcom` degrades `/diagnostic` synchronously to `mailto:diagnostic@nexvalens.com`.

--------------------------------------------------------------------------------

### Additional Resources

*   Predecessor ideation and 7-lens Goldfish review synthesis: [concepts_brief.md](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/11ca8c3d-8c06-4c7c-abaa-5e63e459ec5c/concepts_brief.md)
*   Target repository for infrastructure-as-code, schemas, workflows, and runbooks: `orkestrodev/GTM-OS` (`/home/antigravity/orkestrodev/GTM-OS`)

### Future Improvements

*   **Phase 2 GCC Sovereign Expansion (Metric-Gated at Gate 2):** Unlock dedicated GCC outbound lookalike domain, activate `SUN_THU` workweek scheduling across all n8n reminders, validate USD/SAR/AED `reporting_amount_eur` rollups, and re-open boutique partner recruitment using either Services Pull-Through (20–25% Tier 2/Year-1 Tier 3 Net Collected Cash) or Wholesale "Powered-By" Audit Engine economics with 2-stage milestone deal locks (`provisional_21d` -> `confirmed_90d`) and a frozen House Accounts exclusion list.
*   **Phase 2/3 Opt-In Briefing Distribution (Listmonk):** Unlock self-hosted Listmonk on `briefings.nexvalens.com` only after crossing `>200` opted-in subscribers while infra ops stays `<=1.5 hours/week`, wired via one-way TwentyCRM UUID sync and a monotonic suppression write-back latch.
*   **Phase 3 EU Annex III & Partner Portal (Metric-Gated at Gate 3):** Enable `<15-minute` GDPR Article 17 cross-store erasure automation, enforce country-level UWG §7 cold-email blocks for `DE`/`AT`, publish AEO/GEO "Alternative To" and EU AI Act Art. 12/14 technical guides once case studies exist, and deploy a read-filtered Partner Portal approval queue only after reaching `>=5` active partners and `>=3` deal registrations/month.

--------------------------------------------------------------------------------

## Detailed Implementation Plan

All implementation work targets the `orkestrodev/GTM-OS` repository (`/home/antigravity/orkestrodev/GTM-OS`, currently containing only `docs/designs/`). External frontend updates on `nexvalens.com` are governed via strict contract specification files committed inside `./integrations/` so there is no unverified cross-repo drift. Execution follows Gate 0 (Days 1–5: DNS/domains, TwentyCRM + Cal.com on Türkiye VPS, CRM schema, co-founder brief) before activating the `automation` Docker Compose profile for n8n in Weeks 2–4 (Gate 1). Non-critical CLIs (`promptfoo_diff_cli.py`, `generate_sandbox_config.py`) are marked Week 3–4 optional so Week 1–2 engineering stays focused on Gate 0 infra and client delivery.

### Target Files to Create/Modify

#### 0. `pyproject.toml` (Create)
*   **Type / Scope**: Python Project & Dependency Manifest
*   **Proposed Changes**: Pin Python 3.12+, runtime dependencies (`httpx`, `jsonschema`, `pyyaml`), and dev/CI tools (`pytest`, `pytest-cov`, `ruff`) with `pythonpath = ["."]` so all CLIs and CI checks run reproducibly.

#### 1. `README.md` (Create)
*   **Type / Scope**: Repository Documentation
*   **Proposed Changes**: Document the Phase 1 GTM Operating System architecture, `<=2 hours/week` maintenance rule, n8n kill-switch command (`docker compose -f infra/docker-compose.yml stop n8n`), and relative navigation links to `./infra/README.md`, `./crm/README.md`, `./workflows/README.md`, `./workbench/README.md`, and `./playbooks/README.md`.

#### 2. `.gitignore` (Create)
*   **Type / Scope**: Repository Hygiene / Privacy Control
*   **Proposed Changes**: Exclude `.env`, `*.env.*`, `*.age`, `*.dump`, `*.sqlite`, `local_data/`, and local ASGard audit logs so credentials and KVKK/GDPR personal data can never be committed to Git.

#### 3. `docs/designs/SITEMAP.md` (Create)
*   **Type / Scope**: Design Index Documentation
*   **Proposed Changes**: Initialize the design document registry indexing the finalized Phase 1 GTM Operating System design (`./nexvalens-phase1-gtm-os.md`) with Link, Date, Author (`Jawad`), Components, and Description for future Phase 2/3 specs.

#### 4. `infra/README.md` (Create)
*   **Type / Scope**: Infrastructure Operations Runbook
*   **Proposed Changes**: Step-by-step provisioning and maintenance guide for the Türkiye-resident 16 GB VPS: WireGuard/Tailscale mesh enrollment, `ufw`/`nftables` rules allowing only WireGuard UDP + TCP 80/443, `1–2 GB` `zram`/swap setup, Gate 0 launch without n8n, Gate 1 activation of `--profile automation`, monthly 30-minute pinned-digest upgrade workflow, and `docker compose -f infra/docker-compose.yml stop n8n` kill-switch recovery.

#### 5. `infra/.env.example` (Create)
*   **Type / Scope**: Infrastructure Configuration Template
*   **Proposed Changes**: Enumerate all required environment variables (with safe placeholder values and inline descriptions) for PostgreSQL 16 (`TWENTY_DB_PASSWORD`, `CALCOM_DB_PASSWORD`, `N8N_DB_PASSWORD`), Redis 7, TwentyCRM (`APP_SECRET`, `SERVER_URL`), Cal.com (`NEXTAUTH_SECRET`, `CALENDSO_ENCRYPTION_KEY`, `CALCOM_WEBHOOK_SECRET`, SMTP relay host on `mail.nexvalens.com`), n8n (`N8N_ENCRYPTION_KEY`, `WEBHOOK_SIGNING_SECRET`, `EXECUTIONS_DATA_SAVE_ON_SUCCESS=none`, `EXECUTIONS_DATA_PRUNE=true`, `EXECUTIONS_DATA_MAX_AGE=168`), Telegram ops bot token/chat ID, Healthchecks.io #1/#2 ping URLs, and Türkiye off-box backup storage keys.

#### 6. `infra/docker-compose.yml` (Create)
*   **Type / Scope**: Container Orchestration Manifest
*   **Proposed Changes**: Define 7 pinned-digest containers (`caddy`, `postgres`, `redis`, `twenty-server`, `twenty-worker`, `calcom`, and `n8n` gated behind `profiles: ["automation"]`) with explicit `mem_limit` caps (`256m`, `4g`, `512m`, `2560m`, `1536m`, `2560m`, `2048m`), `NODE_OPTIONS="--max-old-space-size=..."` on Node services, `logging` rotation (`json-file`, `max-size: 10m`, `max-file: 3`), healthchecks, private internal Docker network, and host port bindings strictly limited to WireGuard interface IPs for `twenty-server` and `n8n` UI while exposing only `caddy` on public 80/443.

#### 7. `infra/caddy/Caddyfile` (Create)
*   **Type / Scope**: Reverse Proxy & Ingress Security Configuration
*   **Proposed Changes**: Configure automatic TLS and routing rules using stock Caddy v2 directives (`caddy validate` compatible; `20 req/min/IP` rate limiting enforced at the `nexvalens.com` edge): (a) public `nexvalens.com/api/sim-event` proxying to `n8n:5678/webhook/v1/simulator-event` with `request_body { max_size 64KB }`, (b) public `book.nexvalens.com` proxying to `calcom:3000` with security headers and zero third-party tracker headers, and (c) WireGuard-subnet-only matchers for `crm.internal` (`twenty-server:3000`) and `n8n.internal` (`n8n:5678`).

#### 8. `infra/postgres/init/01_init_databases.sql` (Create)
*   **Type / Scope**: Database Bootstrap Schema
*   **Proposed Changes**: Idempotently create three isolated logical databases (`twenty_db`, `calcom_db`, `n8n_db`) with separate `NOSUPERUSER` roles (`twenty_user`, `calcom_user`, `n8n_user`), `REVOKE ALL ON DATABASE ... FROM PUBLIC`, and per-role `CONNECTION LIMIT`, plus two operational tables inside `n8n_db`:
    *   `dead_letter_events(id BIGSERIAL PRIMARY KEY, received_at TIMESTAMPTZ, workflow_name TEXT, node_name TEXT, http_status INT, error_message TEXT, raw_payload JSONB, replayed_at TIMESTAMPTZ)` (with 30-day TTL cleanup)
    *   `webhook_dedup_events(event_id TEXT PRIMARY KEY, source TEXT, processed_at TIMESTAMPTZ)` with index on `processed_at` for 30-day pruning.

#### 9. `infra/scripts/backup_nightly.sh` (Create)
*   **Type / Scope**: Host Cron Backup Script (03:00 UTC)
*   **Proposed Changes**: Run logical `pg_dump -Fc` separately for `twenty_db`, `calcom_db`, and `n8n_db`; archive `infra/docker-compose.yml` and `infra/caddy/Caddyfile`; verify each dump exceeds `50 KB`; encrypt archives client-side with `age`/`restic`; upload to Türkiye-resident off-box storage with 30-day retention; ping Healthchecks.io #2 strictly on zero-exit success so silent backup failure alerts within 25 hours.

#### 10. `infra/scripts/verify_restore.sh` (Create)
*   **Type / Scope**: Monthly Disaster-Recovery Drill Script
*   **Proposed Changes**: Download the latest encrypted off-box backup, decrypt into a temporary directory, launch a throwaway `postgres:16` container, run `pg_restore` across `twenty_db`, `calcom_db`, and `n8n_db`, execute verification queries (`SELECT count(*) FROM core.workspace` and dynamic `workspace_*.company` count + `dead_letter_events` schema check), output a pass/fail summary, and delete the throwaway container and temp files.

#### 11. `infra/scripts/host_watchdog.sh` (Create)
*   **Type / Scope**: 15-Minute Host Health Cron Script
*   **Proposed Changes**: Inspect root disk usage (`df` threshold `>80%`), kernel OOM kill events in `journalctl`, and any exited or restart-looping containers (`docker ps --filter status=exited`); emit a concise Telegram alert strictly on breach to stay zero-noise.

#### 12. `infra/scripts/export_n8n_workflows.sh` (Create)
*   **Type / Scope**: Nightly Git-Sync Anti-Drift Script
*   **Proposed Changes**: Execute `n8n export:workflow --all` inside the `n8n` container, normalize JSON key ordering, diff against `./workflows/n8n/`, and alert Telegram if unversioned live UI edits exist so workflow state never drifts from Git.

#### 13. `infra/dns/email_dns_blueprint.md` (Create)
*   **Type / Scope**: Email & Domain Deliverability Specification
*   **Proposed Changes**: Document exact DNS records (SPF, DKIM, DMARC `p=reject` with Cloudflare/Postmark `rua=`, MTA-STS, TLS-RPT, apex 301 redirects) for `nexvalens.com` (warm), `mail.nexvalens.com` (EU transactional starter relay), `delivery@nexvalens.com` (air-gapped), and the 2 EU/Swiss-hosted secondary cold domains (Track 1 TR, Track 2 Displaced SaaS), plus the 14–21 day warmup ramp (`5 -> 10 -> 15 -> 25/day`) and Friday M365/Gmail seed test protocol.

#### 14. `crm/README.md` (Create)
*   **Type / Scope**: CRM Schema & Data Governance Documentation
*   **Proposed Changes**: Document the standard-objects-only rule, append-only field naming convention (`deprecated_` prefixing), overwrite-protection contract, monotonic suppression latch, and instructions for verifying saved views after schema setup.

#### 15. `crm/schema/twenty_custom_fields.json` (Create)
*   **Type / Scope**: Declarative CRM Schema Definition
*   **Proposed Changes**: Machine-readable manifest listing every custom field name, data type, enum option list, and required/write-once metadata across TwentyCRM's standard `Company`, `Person`, and `Opportunity` objects (covering `phase_cohort`, `sim_token`, `last_seen_at`, `penetration_stage`, `workweek_profile`, `target_frameworks`, `cto/ciso/dpo_touched`, `buying_role`, `email_status`, `data_regime`, `lawful_basis`, `contact_consent_status`, `source_provenance`, `offer_tier`, `parent_opportunity_id`, `contract_amount`/`contract_currency`, frozen `reporting_amount_eur`/`fx_rate_snapshot`/`fx_rate_date`, `personas_engaged_count`, `tier1_delivered_at`, `tier2_credit_expires_at`, and dormant Phase 2 partner fields).

#### 16. `crm/scripts/apply_schema.py` (Create)
*   **Type / Scope**: Python Schema Migration CLI
*   **Proposed Changes**: Implement CLI (`--config crm/schema/twenty_custom_fields.json --dry-run|--apply`) querying TwentyCRM's Metadata GraphQL/REST API over the WireGuard interface, creating missing custom fields and enum values idempotently, seeding the `System Canary` Company record, and aborting with non-zero exit code if any destructive rename or deletion is detected.

#### 17. `crm/scripts/import_accounts.py` (Create)
*   **Type / Scope**: Python Idempotent Account/Contact Importer
*   **Proposed Changes**: Implement CLI (`--file <csv_path> --dry-run|--apply`) validating required fields (`domain`, `phase_cohort`, `workweek_profile`, `data_regime`, `lawful_basis`, `source_provenance`), upserting `Company` by normalized domain and `Person` by lowercase email, refusing to overwrite non-empty human-curated fields (`notes`, `first_touch_source`, `penetration_stage`), enforcing the monotonic suppression latch (`unsubscribed`/`do_not_contact`/`erasure_requested`/`Bounced` cannot revert to `active`), and freezing FX snapshots on imported opportunities.

#### 18. `crm/views/saved_views_spec.md` (Create)
*   **Type / Scope**: CRM Operational Views Specification
*   **Proposed Changes**: Define exact filter expressions, grouping, and visible columns for the 3 saved TwentyCRM views (`Phase-1 Active Account Funnel`, `Qualified Tier 1 Pipeline & Stale >14d Deals`, `Credit-Window Conversion Ledger`) plus the `System Canary` sentinel Company record required by `wf-01-intake`.

#### 19. `workflows/README.md` (Create)
*   **Type / Scope**: n8n Governance & Rollback Runbook
*   **Proposed Changes**: Codify the hard `<=3` business workflow cap, duplicate-and-test (`v1 -> v2` against synthetic `TestCorp`) editing protocol, 7-day inactive retention of `v1`, and `git checkout <tag>` + `n8n import:workflow` rollback steps.

#### 20. `workflows/n8n/wf-00-error-dlq.json` (Create)
*   **Type / Scope**: n8n Global Error Workflow Definition
*   **Proposed Changes**: Define the global error-trigger workflow bound to `wf-01..03` that inserts execution metadata and raw failed payload into `n8n_db.dead_letter_events` and sends a 4-line Telegram alert (`Workflow | Node | HTTP Code | Execution Link`).

#### 21. `workflows/n8n/wf-01-intake.json` (Create)
*   **Type / Scope**: n8n Deterministic Intake Workflow Definition
*   **Proposed Changes**: Handle `POST /webhook/v1/simulator-event` and Cal.com `BOOKING_CREATED` webhooks: validate JSON schema, drop honeypot and `?internal=1` hits, check/insert `event_id` into `webhook_dedup_events`, short-circuit `canary == true` to update TwentyCRM `System Canary` (`last_seen_at`) and ping Healthchecks.io #1, upsert `Company`/`Person`/`Opportunity` without overwriting human notes (carrying `scenarios`, `framework`, `sim_token`), and send a 4-line Telegram alert.

#### 22. `workflows/n8n/wf-02-credit-alerts.json` (Create)
*   **Type / Scope**: n8n Credit-Window Reminder Workflow Definition
*   **Proposed Changes**: Daily 08:00 UTC schedule querying TwentyCRM for completed `tier_1_diagnostic` Opportunities with open credit windows; skip accounts on weekend days based on `Company.workweek_profile` (`MON_FRI` vs. `SUN_THU`); dispatch internal Telegram reminders to Jawad at Day 14, Day 30, and Day 45 before `tier2_credit_expires_at` (zero outbound prospect emails).

#### 23. `workflows/n8n/wf-03-friday-kpi.json` (Create)
*   **Type / Scope**: n8n Weekly KPI Digest Workflow Definition
*   **Proposed Changes**: Friday 15:00 TRT cron aggregating the 4 low-N execution counters from TwentyCRM API and non-PII simulator counters (Weekly Triage + `>=2`-persona Scoping calls held, Phase-1 Active Account Funnel counts, Normalized-EUR Tier 1 pipeline + paid count + median days to kickoff + stale `>14d` deals, Credit-Window Conversion Ledger) and posting one plain-text Telegram summary.

#### 24. `integrations/simulator/webhook_v1_contract.json` (Create)
*   **Type / Scope**: JSON Schema API Contract
*   **Proposed Changes**: Pin the versioned `POST /api/sim-event` payload schema (`event_id`, `session_id`, `sim_token`, `scenarios_run[]`, `attack_runs_count`, `framework_selected`, `canary`, optional `work_email`, `honeypot`) shared by `nexvalens.com` frontend, Caddy body limits, `wf-01-intake`, and contract tests.

#### 25. `integrations/simulator/templates/vertical_configs.schema.json` (Create)
*   **Type / Scope**: Simulator Template Schema & Presets
*   **Proposed Changes**: Define the JSON schema and 4 reusable vertical presets (`tr_banking_sql_mcp`, `saas_multitenant_rag`, `fintech_health_agent`, `promptfoo_llmguard_diff`) including synthetic schemas, regulatory clauses, and mandatory 21-day `expires_at` metadata for unlisted per-account sandboxes (`nexvalens.com/s/<sim_token>`).

#### 26. `integrations/diagnostic/diagnostic_page_spec.md` (Create)
*   **Type / Scope**: External Website Integration Contract (`nexvalens.com`)
*   **Proposed Changes**: Specify the exact UI/integration contract for `nexvalens.com`: 3 threat-first simulator entries, `>=2`-run non-blocking bottom bar passing `?scenarios=&framework=&ref=<sim_token>`, self-hosted Cal.com embed (`book.nexvalens.com`), above-the-fold sovereignty trust strip + Mutual NDA PDF link, max 3 required inputs + optional colleague email, Cloudflare Turnstile + `\$25/day` LLM cap, zero third-party cookies/prompt retention, and synchronous `mailto:diagnostic@nexvalens.com` failure fallback.

#### 27. `workbench/README.md` (Create)
*   **Type / Scope**: Local Operator Workbench Documentation
*   **Proposed Changes**: Document installation and launch of the local NexValens ASGard proxy in front of Claude Code, fail-closed verification steps, the Friday 60-minute public company research ritual, and daily 1-command WhatsApp/LinkedIn note capture into TwentyCRM.

#### 28. `workbench/asgard/claude_code_proxy_policy.yaml` (Create)
*   **Type / Scope**: Local NexValens ASGard Runtime Policy
*   **Proposed Changes**: Define fail-closed inline proxy rules for local Claude Code sessions: redact PII entities (`email`, `phone`, `person_name`, `tckn`, `iban`, API keys/bearer tokens) before requests reach external LLM endpoints, block tool execution against disallowed paths (`local_data/raw_pii/`), verify SSE streaming passthrough, and write tamper-evident local session logs usable as live demo proof.

#### 29. `workbench/scripts/public_signal_collector.py` (Create)
*   **Type / Scope**: Local Public Company-Signal CLI
*   **Proposed Changes**: Implement CLI (`--companies <csv> --output <dir> --provider firecrawl|local`) scraping strictly public company artifacts (GitHub repos referencing `promptfooconfig.yaml`/`llm-guard`, engineering blogs, public job posts, filings), explicitly rejecting LinkedIn URLs and stripping personal email patterns so zero personal PII is scraped, and emitting source-cited Markdown briefs ready for Friday review.

#### 30. `workbench/scripts/promptfoo_diff_cli.py` (Create)
*   **Type / Scope**: Local Displaced-SaaS Wedge CLI
*   **Proposed Changes**: Implement CLI (`--input <promptfooconfig.yaml|llmguard.json> --out <report.md>`) parsing a prospect's voluntarily shared legacy config, running synthetic SQL/MCP/indirect-injection test suites via the Model Validation Platform, and outputting a 1-page **Runtime Blind-Spot Diff** for the 48-hour displaced-SaaS offer.

#### 31. `workbench/scripts/generate_sandbox_config.py` (Create)
*   **Type / Scope**: Local Sandbox Token Generator CLI
*   **Proposed Changes**: Implement CLI (`--company-slug <slug> --template <preset_id> --ttl-days 21`) generating a validated vertical sandbox JSON config + unique non-PII `sim_token`, registering the token onto the matching TwentyCRM `Company`, and outputting the shareable `https://nexvalens.com/s/<sim_token>` URL.

#### 32. `workbench/scripts/verify_emails_batch.py` (Create)
*   **Type / Scope**: Pre-Send Email Verification CLI
*   **Proposed Changes**: Implement CLI (`--dry-run|--apply`) pulling `Unverified` Phase 1 `Person` records from TwentyCRM, running pre-send verification via the configured verification API credits, updating `email_status` (`Verified` | `Bounced`) under the monotonic suppression latch, and exiting non-zero if projected batch bounce risk exceeds `2%`.

#### 33. `playbooks/README.md` (Create)
*   **Type / Scope**: Commercial Operating System Index
*   **Proposed Changes**: Document the Two-Mode Daily Operator Cadence (`Selling Mode` vs. `Delivery Surge Mode` with `WIP <= 1` and protected `09:00–10:30` commercial floor), Friday 2-hour ops block checklist, and links to `./cofounder_warm_intro_brief.md`, `./two_stage_sales_protocol.md`, `./diagnostic_harness_runbook.md`, and `./phase_gates_checklist.md`.

#### 34. `playbooks/cofounder_warm_intro_brief.md` (Create)
*   **Type / Scope**: Co-Founder Warm Intro SOP & Template
*   **Proposed Changes**: Standardize the Monday 08:30 brief (max 3–5 pre-verified 1st-degree targets per co-founder, verified trigger, 15-min walkthrough/2026 AI SQL/MCP benchmark goal, copy-paste double opt-in for WhatsApp/LinkedIn/email, `SENT | WEAK TIE | NOT NOW` status response, and Friday 3-line loop closure).

#### 35. `playbooks/two_stage_sales_protocol.md` (Create)
*   **Type / Scope**: Sales Execution & Offer-Ladder Playbook
*   **Proposed Changes**: Detail Stage 1 (15-min single-persona triage + same-day 1-page CISO/Compliance Exposure Memo template), Stage 2 (30-min `>=2`-persona scoping), 5-minute disqualification filter (Fortune 500 ELA / zero active agents), zero-access Tier 1 SOW checklist, Shadow-Mode Tier 2 SOW with 45–60 day credit clause, and the 1-page ad-hoc third-party referral note (10–15% cash-on-collection only during M1–M4).

#### 36. `playbooks/diagnostic_harness_runbook.md` (Create)
*   **Type / Scope**: Automated Tier 1 Delivery & Policy-Pack Runbook
*   **Proposed Changes**: Define engineering co-founder (`>=80%` effort) vs. Jawad (`<=8–15 hrs` commercial coordination) RACI for running the automated 5–10 business-day Model Validation harness inside isolated client workspaces, packaging the executable ASGard Policy Pack for Tier 2, and extracting one anonymized exploit brief per diagnostic for native LinkedIn distribution.

#### 37. `playbooks/phase_gates_checklist.md` (Create)
*   **Type / Scope**: Metric-Gated Rollout & Compliance Checklist
*   **Proposed Changes**: Define explicit Go/No-Go exit checks and rollback triggers for Gate 0 (Week 1), Gate 1 (Week 4), Gate 2 (Phase 2 GCC unlock + partner re-opening), and Gate 3 (Phase 3 EU Annex III unlock including `<15m` GDPR Art. 17 erasure runbook and DE/AT UWG §7 cold-email block).

#### 38. `.github/workflows/daily_canary.yml` (Create)
*   **Type / Scope**: External Synthetic Monitoring CI Job
*   **Proposed Changes**: Scheduled daily cron (07:00 UTC) posting a signed synthetic `{"canary": true}` event conforming to `integrations/simulator/webhook_v1_contract.json` to `https://nexvalens.com/api/sim-event` and failing the workflow if HTTP status is non-200 (downstream TwentyCRM update triggers Healthchecks.io #1).

#### 39. `.github/workflows/ci_validate.yml` (Create)
*   **Type / Scope**: Pull-Request Validation CI Job
*   **Proposed Changes**: Run `docker compose config`, Caddyfile syntax validation, JSON Schema validation across `crm/schema/`, `workflows/n8n/`, and `integrations/simulator/`, Python linting (`ruff`), `pytest`, and secret/PII regex checks on every push and PR.

#### 40. `tests/test_crm_contracts.py` (Create)
*   **Type / Scope**: Unit Test Suite (CRM Governance)
*   **Proposed Changes**: Test `apply_schema.py` idempotency and destructive-change refusal, `import_accounts.py` overwrite protection (non-empty `notes`/`first_touch_source` preserved), monotonic suppression latch (cannot revert `do_not_contact`/`Bounced` to `active`), and frozen FX snapshot math across `EUR`/`TRY`/`USD`.

#### 41. `tests/test_workbench_guardrails.py` (Create)
*   **Type / Scope**: Unit Test Suite (Workbench & Privacy Guardrails)
*   **Proposed Changes**: Test `public_signal_collector.py` rejection of LinkedIn domains and personal emails, `verify_emails_batch.py` `<2%` bounce gate enforcement, `promptfoo_diff_cli.py` config parsing and report generation, `generate_sandbox_config.py` 21-day expiry validation, and fail-closed blocking when the local ASGard proxy endpoint is unavailable.

#### 42. `tests/test_webhook_contracts.py` (Create)
*   **Type / Scope**: Contract Test Suite (Ingress & Workflows)
*   **Proposed Changes**: Validate `integrations/simulator/webhook_v1_contract.json` against valid simulator, Cal.com, and canary fixtures; assert rejection of non-empty `honeypot`, invalid tokens, missing `event_id`, and `>64 KB` payloads; assert `wf-01..03` JSON exports reference `wf-00-error-dlq` as their error handler and contain no hardcoded credentials.

### Verification Plan

*   **Static & Configuration Validation:**
    *   `docker compose -f infra/docker-compose.yml --profile automation config --quiet` (verifies pinned digests, memory limits, and profile separation).
    *   `caddy validate --config infra/caddy/Caddyfile` (verifies public/WireGuard route matchers and rate limits).
    *   `ruff check crm workbench tests` and JSON Schema validation across `crm/schema/`, `workflows/n8n/`, and `integrations/`.
*   **Unit & Contract Tests:**
    *   `pytest tests/ --cov=crm --cov=workbench --cov-fail-under=85` (validates CRM idempotency, overwrite protection, monotonic suppression latch, `<2%` bounce gate, LinkedIn/PII scraper rejection, and fail-closed ASGard wrapper).
*   **Integration, Security & Disaster-Recovery Drills (Gate 0 & Gate 1 Exit Criteria):**
    *   *Network Surface Probe:* External port scan against the Türkiye VPS confirming only TCP 80/443 respond publicly while TwentyCRM, n8n UI, PostgreSQL, Redis, and SSH are unreachable outside WireGuard.
    *   *End-to-End Synthetic Canary:* Trigger `.github/workflows/daily_canary.yml` manually and verify `System Canary` updates in TwentyCRM and Healthchecks.io #1 turns green.
    *   *Kill-Switch & Degradation Drill:* Execute `docker compose -f infra/docker-compose.yml stop n8n`; confirm TwentyCRM remains usable over WireGuard, Cal.com confirms a test booking by email, and `/diagnostic` presents the `mailto:diagnostic@nexvalens.com` fallback; restart n8n and verify a forced synthetic failure writes cleanly to `n8n_db.dead_letter_events` and alerts Telegram.
    *   *Backup & Restore Drill:* Execute `infra/scripts/backup_nightly.sh` followed by `infra/scripts/verify_restore.sh` and confirm encrypted off-box upload, `SELECT count(*) FROM core.workspace` match, and Healthchecks.io #2 green.
    *   *Deliverability & Domain Hygiene Check:* Verify SPF, DKIM, and DMARC `p=reject` on `nexvalens.com`; confirm `>90%` inbox placement on M365 and Google seed tests for both warmed EU/Swiss secondary domains before Gate 1 cold outreach starts.
    *   *Local ASGard Fail-Closed & Streaming Check:* Stop local ASGard proxy and verify Claude Code refuses outbound LLM requests; restart local ASGard, verify Anthropic SSE streaming works interactively, and confirm a synthetic test PII token is redacted before egress and written to the local ASGard audit log.

--------------------------------------------------------------------------------

<!-- Provenance: Indicates initial structural drafting via EGM. -->

*Drafted with EGM*



