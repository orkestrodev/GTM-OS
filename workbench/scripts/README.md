# `workbench/scripts`

## Overview
Local operator CLIs for public company-signal collection, pre-send email verification, 48-hour Promptfoo/LLM Guard blind-spot diffs, and unlisted per-account sandbox generation.

## Interface
- `public_signal_collector.py:validate_public_url`, `strip_personal_emails`, `check_asgard_proxy`, `main` (`--companies`, `--output`, `--provider`)
- `verify_emails_batch.py:evaluate_bounce_gate`, `main` (`--dry-run | --apply`)
- `promptfoo_diff_cli.py:generate_diff_report`, `main` (`--input`, `--out`)
- `generate_sandbox_config.py:build_sandbox_config`, `main` (`--company-slug`, `--template`, `--ttl-days`, `--out`)

## Invariants
- `public_signal_collector.py:validate_public_url` MUST reject `BANNED_HOSTS` (`linkedin.com`).
- `public_signal_collector.py:check_asgard_proxy` MUST fail closed if no proxy URL is configured.
- `verify_emails_batch.py:evaluate_bounce_gate` MUST enforce `max_rate <= 0.02` (`2%`).
- `generate_sandbox_config.py:build_sandbox_config` MUST enforce `1 <= ttl_days <= 30` and 128-bit random `sim_token`.

## Side Effects
- Reads local CSV/YAML files and writes local JSON/Markdown outputs.

## Verification
- Run: `pytest tests/test_workbench_guardrails.py`
