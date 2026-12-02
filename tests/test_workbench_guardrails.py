from pathlib import Path

import pytest

from workbench.scripts.generate_sandbox_config import build_sandbox_config
from workbench.scripts.promptfoo_diff_cli import generate_diff_report
from workbench.scripts.public_signal_collector import (
    check_asgard_proxy,
    strip_personal_emails,
    validate_public_url,
)
from workbench.scripts.verify_emails_batch import evaluate_bounce_gate


def test_public_signal_collector_blocks_linkedin_and_strips_emails():
    validate_public_url("https://github.com/org/repo")
    with pytest.raises(ValueError, match="Blocked banned"):
        validate_public_url("https://www.linkedin.com/in/ciso-example")
    assert strip_personal_emails("Contact alice@example.com") == "Contact [REDACTED_EMAIL]"


def test_asgard_proxy_fail_closed():
    with pytest.raises(RuntimeError, match="fail-closed"):
        check_asgard_proxy(None)
    check_asgard_proxy("http://127.0.0.1:8080")


def test_bounce_gate_and_sandbox_token():
    assert evaluate_bounce_gate(100, 2) is True
    assert evaluate_bounce_gate(100, 3) is False
    cfg = build_sandbox_config("acme", "tr_banking_sql_mcp", ttl_days=21)
    assert len(cfg["sim_token"]) == 32
    with pytest.raises(ValueError):
        build_sandbox_config("acme", "tr_banking_sql_mcp", ttl_days=45)


def test_promptfoo_diff_cli(tmp_path: Path):
    cfg = tmp_path / "promptfooconfig.yaml"
    cfg.write_text("providers:\n  - openai:gpt-4o\n", encoding="utf-8")
    report = generate_diff_report(cfg)
    assert "Legacy providers detected: 1" in report
