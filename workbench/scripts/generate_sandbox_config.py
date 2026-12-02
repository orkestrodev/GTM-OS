"""Week 3-4 Optional: Per-account unlisted simulator sandbox config generator."""

from __future__ import annotations

import argparse
import json
import secrets
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


def build_sandbox_config(company_slug: str, preset_id: str, ttl_days: int = 21) -> dict[str, Any]:
    if ttl_days <= 0 or ttl_days > 30:
        raise ValueError("ttl_days must be between 1 and 30.")
    token = secrets.token_hex(16)  # 128-bit random opaque token
    expires_at = (datetime.now(timezone.utc) + timedelta(days=ttl_days)).isoformat()
    return {
        "sim_token": token,
        "preset_id": preset_id,
        "company_slug": company_slug,
        "expires_at": expires_at,
        "synthetic_schema": {"preset": preset_id, "pii": False},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate unlisted sandbox config.")
    parser.add_argument("--company-slug", required=True)
    parser.add_argument("--template", required=True)
    parser.add_argument("--ttl-days", type=int, default=21)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    cfg = build_sandbox_config(args.company_slug, args.template, args.ttl_days)
    if args.out:
        args.out.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
    print(f"https://nexvalens.com/s/{cfg['sim_token']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
