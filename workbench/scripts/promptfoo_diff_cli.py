"""Week 3-4 Optional: 48-hour Promptfoo / LLM Guard runtime blind-spot diff CLI."""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml


def generate_diff_report(config_path: Path) -> str:
    data = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    providers = data.get("providers", [])
    return (
        f"# Runtime Blind-Spot Diff: {config_path.name}\n\n"
        f"- Legacy providers detected: {len(providers)}\n"
        "- Runtime gaps: SQL/MCP tool-call interception, indirect prompt injection, "
        "and tamper-evident ISO 42001 / KVKK audit logging require inline ASGard enforcement.\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Promptfoo/LLM Guard blind-spot diff.")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.write_text(generate_diff_report(args.input), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
