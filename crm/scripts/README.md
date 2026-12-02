# `crm/scripts`

## Overview
Idempotent Python CLIs for applying TwentyCRM custom fields, seeding `System Canary`, and importing accounts/contacts with overwrite protection.

## Interface
- `apply_schema.py:load_schema`, `diff_fields`, `apply_schema`, `main` (`--config`, `--dry-run | --apply`)
- `import_accounts.py:normalize_domain`, `normalize_email`, `compute_frozen_eur`, `merge_preserving_human_fields`, `validate_row`, `import_csv`, `main` (`--file`, `--dry-run | --apply`)

## Invariants
- `apply_schema.py:diff_fields` MUST abort if any non-`deprecated_` existing field is missing from the target schema.
- `import_accounts.py:merge_preserving_human_fields` MUST NOT overwrite non-empty `PROTECTED_HUMAN_FIELDS` (`notes`, `first_touch_source`, `penetration_stage`, `buying_role`) and MUST enforce the monotonic suppression latch (`SUPPRESSED_CONSENT_STATES`, `Bounced`).

## Side Effects
- Reads `TWENTY_SERVER_URL` and `TWENTY_API_TOKEN`; issues HTTP GET/POST requests to TwentyCRM REST APIs when `--apply` is passed.

## Verification
- Run: `pytest tests/test_crm_contracts.py`
