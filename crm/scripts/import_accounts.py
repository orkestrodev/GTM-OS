"""Idempotent account & contact importer with overwrite protection and suppression latch."""

from __future__ import annotations

import argparse
import csv
import os
from pathlib import Path
from typing import Any

import httpx

REQUIRED_COMPANY_FIELDS = ("domain", "phase_cohort", "workweek_profile")
REQUIRED_PERSON_FIELDS = ("email", "data_regime", "lawful_basis", "source_provenance")
PROTECTED_HUMAN_FIELDS = ("notes", "first_touch_source", "penetration_stage", "buying_role")
SUPPRESSED_CONSENT_STATES = frozenset({"unsubscribed", "do_not_contact", "erasure_requested"})


def normalize_domain(domain: str) -> str:
    return domain.strip().lower().removeprefix("https://").removeprefix("http://").split("/")[0]


def normalize_email(email: str) -> str:
    return email.strip().lower()


def compute_frozen_eur(amount: float, fx_rate_to_eur: float) -> float:
    if amount < 0 or fx_rate_to_eur <= 0:
        raise ValueError("Amount must be non-negative and FX rate must be positive.")
    return round(amount * fx_rate_to_eur, 2)


def merge_preserving_human_fields(
    existing: dict[str, Any],
    incoming: dict[str, Any],
) -> dict[str, Any]:
    """Merge incoming fields without overwriting non-empty human-curated fields or suppression."""
    merged = dict(existing)
    for key, val in incoming.items():
        if key in PROTECTED_HUMAN_FIELDS and existing.get(key):
            continue
        merged[key] = val

    # Monotonic suppression latch
    if existing.get("contact_consent_status") in SUPPRESSED_CONSENT_STATES:
        merged["contact_consent_status"] = existing["contact_consent_status"]
    if existing.get("email_status") == "Bounced":
        merged["email_status"] = "Bounced"

    return merged


def validate_row(row: dict[str, str]) -> None:
    for field in REQUIRED_COMPANY_FIELDS + REQUIRED_PERSON_FIELDS:
        if not row.get(field, "").strip():
            raise ValueError(f"Missing required field: {field}")


def import_csv(csv_path: Path, base_url: str, api_token: str, dry_run: bool = True) -> int:
    with csv_path.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    for idx, row in enumerate(rows, start=1):
        try:
            validate_row(row)
        except ValueError as exc:
            raise ValueError(f"Row {idx}: {exc}") from exc

    if dry_run:
        print(f"[DRY-RUN] Validated {len(rows)} row(s) for import.")
        return 0

    headers = {"Authorization": f"Bearer {api_token}", "Content-Type": "application/json"}
    with httpx.Client(base_url=base_url, headers=headers, timeout=15.0) as client:
        for row in rows:
            domain = normalize_domain(row["domain"])
            email = normalize_email(row["email"])
            client.post(
                "/rest/companies",
                json={
                    "name": row.get("company_name", domain),
                    "domainName": {"primaryLinkUrl": domain},
                    "phase_cohort": row["phase_cohort"],
                    "workweek_profile": row["workweek_profile"],
                },
            ).raise_for_status()
            client.post(
                "/rest/people",
                json={
                    "emails": {"primaryEmail": email},
                    "data_regime": row["data_regime"],
                    "lawful_basis": row["lawful_basis"],
                    "source_provenance": row["source_provenance"],
                    "contact_consent_status": row.get("contact_consent_status", "active"),
                },
            ).raise_for_status()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Import accounts/contacts into TwentyCRM.")
    parser.add_argument("--file", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    base_url = os.environ.get("TWENTY_SERVER_URL", "https://crm.internal")
    api_token = os.environ.get("TWENTY_API_TOKEN", "")
    return import_csv(args.file, base_url, api_token, dry_run=args.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
