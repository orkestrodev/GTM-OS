"""Public company-signal collector (strictly bans LinkedIn and personal PII)."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path
from urllib.parse import urlparse

BANNED_HOSTS = ("linkedin.com", "www.linkedin.com")
EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")


def validate_public_url(url: str) -> None:
    host = (urlparse(url).hostname or "").lower()
    if any(host == b or host.endswith(f".{b}") for b in BANNED_HOSTS):
        raise ValueError(f"Blocked banned personal/social host: {host}")


def strip_personal_emails(text: str) -> str:
    return EMAIL_RE.sub("[REDACTED_EMAIL]", text)


def check_asgard_proxy(proxy_url: str | None) -> None:
    if not proxy_url:
        raise RuntimeError("ASGard proxy URL is required (fail-closed policy).")


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect public company signals.")
    parser.add_argument("--companies", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--provider", choices=["firecrawl", "local"], default="local")
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)
    with args.companies.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            url = row.get("public_url", "").strip()
            if url:
                validate_public_url(url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
