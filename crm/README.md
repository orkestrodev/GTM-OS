# CRM Schema & Data Governance (`crm/`)

TwentyCRM is the sole canonical system of record.

## Rules
1. **Standard Objects Only:** Custom fields are added strictly to `Company`, `Person`, and `Opportunity` (no custom objects in Phase 1).
2. **Append-Only Schema:** Never rename or delete field API names or enum keys; prefix obsolete keys with `deprecated_`.
3. **Overwrite Protection:** Automated imports and n8n workflows never overwrite non-empty human-curated fields (`notes`, `first_touch_source`, `penetration_stage`, `buying_role`).
4. **Monotonic Suppression Latch:** Once `Person.contact_consent_status` is `unsubscribed`, `do_not_contact`, or `erasure_requested` (or `email_status` is `Bounced`), no automated job may revert it to `active`.

## Subdirectories & Boundaries
- `scripts`: [./scripts/README.md](./scripts/README.md) - Idempotent TwentyCRM schema applier (`apply_schema.py`) and account/contact importer (`import_accounts.py`).

