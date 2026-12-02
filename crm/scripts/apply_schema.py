"""Idempotent TwentyCRM custom-field schema applier and System Canary seeder."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

import httpx


def load_schema(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def diff_fields(
    desired_objects: dict[str, list[dict[str, Any]]],
    existing_objects: dict[str, set[str]],
) -> tuple[list[tuple[str, dict[str, Any]]], list[tuple[str, str]]]:
    """Return (fields_to_create, destructive_missing_fields)."""
    to_create: list[tuple[str, dict[str, Any]]] = []
    destructive: list[tuple[str, str]] = []
    for obj_name, fields in desired_objects.items():
        desired_names = {f["name"] for f in fields}
        existing_names = existing_objects.get(obj_name, set())
        for f in fields:
            if f["name"] not in existing_names:
                to_create.append((obj_name, f))
        for existing_name in existing_names:
            if existing_name not in desired_names and not existing_name.startswith("deprecated_"):
                destructive.append((obj_name, existing_name))
    return to_create, destructive


def apply_schema(
    schema_path: Path,
    base_url: str,
    api_token: str,
    dry_run: bool = True,
) -> int:
    schema = load_schema(schema_path)
    headers = {"Authorization": f"Bearer {api_token}", "Content-Type": "application/json"}

    with httpx.Client(base_url=base_url, headers=headers, timeout=15.0) as client:
        resp = client.get("/rest/metadata/objects")
        resp.raise_for_status()
        existing_objects: dict[str, set[str]] = {}
        for obj in resp.json().get("data", []):
            existing_objects[obj["nameSingular"]] = {f["name"] for f in obj.get("fields", [])}

        to_create, destructive = diff_fields(schema["objects"], existing_objects)
        if destructive:
            print(f"ERROR: Destructive schema drift detected: {destructive}", file=sys.stderr)
            return 2

        if dry_run:
            print(f"[DRY-RUN] Would create {len(to_create)} field(s) and ensure System Canary.")
            return 0

        for obj_name, field in to_create:
            payload = {"objectName": obj_name, **field}
            client.post("/rest/metadata/fields", json=payload).raise_for_status()

        # Idempotently seed System Canary Company record
        canary_resp = client.get("/rest/companies", params={"filter": "name[eq]:System Canary"})
        canary_resp.raise_for_status()
        if not canary_resp.json().get("data"):
            client.post(
                "/rest/companies",
                json={"name": "System Canary", "domainName": {"primaryLinkUrl": "canary.internal"}},
            ).raise_for_status()

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply TwentyCRM custom fields idempotently.")
    parser.add_argument("--config", type=Path, default=Path("crm/schema/twenty_custom_fields.json"))
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    args = parser.parse_args()

    base_url = os.environ.get("TWENTY_SERVER_URL", "https://crm.internal")
    api_token = os.environ.get("TWENTY_API_TOKEN", "")
    return apply_schema(args.config, base_url, api_token, dry_run=args.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
