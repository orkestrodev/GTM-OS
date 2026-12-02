# TwentyCRM Saved Views & Canary Specification

## 1. `Phase-1 Active Account Funnel` (Company View)
* **Filter:** `phase_cohort IN (Phase1_TR_MidMarket, Phase1_Displaced_SaaS, Phase1_TR_Bank_Seed)` AND `name != "System Canary"`
* **Group By:** `penetration_stage`
* **Columns:** `name`, `phase_cohort`, `cto_touched`, `ciso_touched`, `dpo_touched`, `first_touch_source`, `last_seen_at`

## 2. `Qualified Tier 1 Pipeline & Stale >14d Deals` (Opportunity View)
* **Filter:** `offer_tier == tier_1_diagnostic` AND `stage NOT IN (Closed Won, Closed Lost)`
* **Columns:** `name`, `company`, `stage`, `reporting_amount_eur`, `personas_engaged_count`, `updatedAt`

## 3. `Credit-Window Conversion Ledger` (Opportunity View)
* **Filter:** `offer_tier == tier_1_diagnostic` AND `tier1_delivered_at IS NOT NULL`
* **Columns:** `company`, `tier1_delivered_at`, `tier2_credit_expires_at`, `tier2_credit_amount_eur`, `stage`

## 4. `System Canary` Sentinel Record
* **Name:** `System Canary` (`domainName: canary.internal`), seeded idempotently by `crm/scripts/apply_schema.py` and updated daily by `wf-01-intake`.
