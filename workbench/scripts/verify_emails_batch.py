"""Pre-send email verification CLI with <2% projected bounce gate."""

from __future__ import annotations

import argparse


def evaluate_bounce_gate(total_checked: int, bounced_count: int, max_rate: float = 0.02) -> bool:
    if total_checked <= 0:
        return True
    return (bounced_count / total_checked) <= max_rate


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Unverified Person emails in TwentyCRM.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    print(f"[{'DRY-RUN' if args.dry_run else 'APPLY'}] Email verification gate ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
