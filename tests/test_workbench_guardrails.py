from pathlib import Path

import pytest

from workbench.scripts.generate_sandbox_config import build_sandbox_config
from workbench.scripts.generate_sandbox_config import main as sandbox_main
from workbench.scripts.promptfoo_diff_cli import generate_diff_report
from workbench.scripts.promptfoo_diff_cli import main as promptfoo_main
from workbench.scripts.public_signal_collector import (
    check_asgard_proxy,
    strip_personal_emails,
    validate_public_url,
)
from workbench.scripts.public_signal_collector import main as signal_main
from workbench.scripts.verify_emails_batch import evaluate_bounce_gate
from workbench.scripts.verify_emails_batch import main as verify_main


def test_public_signal_collector_blocks_linkedin_and_strips_emails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    validate_public_url("https://github.com/org/repo")
    with pytest.raises(ValueError, match="Blocked banned"):
        validate_public_url("https://www.linkedin.com/in/ciso-example")
    assert strip_personal_emails("Contact alice@example.com") == "Contact [REDACTED_EMAIL]"

    csv_file = tmp_path / "companies.csv"
    csv_file.write_text("public_url\nhttps://github.com/org/repo\n", encoding="utf-8")
    out_dir = tmp_path / "out"
    monkeypatch.setattr(
        "sys.argv",
        [
            "public_signal_collector.py",
            "--companies",
            str(csv_file),
            "--output",
            str(out_dir),
        ],
    )
    assert signal_main() == 0
    assert out_dir.exists()


def test_asgard_proxy_fail_closed():
    with pytest.raises(RuntimeError, match="fail-closed"):
        check_asgard_proxy(None)
    check_asgard_proxy("http://127.0.0.1:8080")


def test_bounce_gate_and_sandbox_token(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    assert evaluate_bounce_gate(0, 0) is True
    assert evaluate_bounce_gate(100, 2) is True
    assert evaluate_bounce_gate(100, 3) is False

    monkeypatch.setattr("sys.argv", ["verify_emails_batch.py", "--dry-run"])
    assert verify_main() == 0

    cfg = build_sandbox_config("acme", "tr_banking_sql_mcp", ttl_days=21)
    assert len(cfg["sim_token"]) == 32
    with pytest.raises(ValueError):
        build_sandbox_config("acme", "tr_banking_sql_mcp", ttl_days=45)

    out_json = tmp_path / "sandbox.json"
    monkeypatch.setattr(
        "sys.argv",
        [
            "generate_sandbox_config.py",
            "--company-slug",
            "acme",
            "--template",
            "tr_banking_sql_mcp",
            "--out",
            str(out_json),
        ],
    )
    assert sandbox_main() == 0
    assert out_json.exists()


def test_promptfoo_diff_cli(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    cfg = tmp_path / "promptfooconfig.yaml"
    cfg.write_text("providers:\n  - openai:gpt-4o\n", encoding="utf-8")
    report = generate_diff_report(cfg)
    assert "Legacy providers detected: 1" in report

    out_md = tmp_path / "diff.md"
    monkeypatch.setattr(
        "sys.argv",
        ["promptfoo_diff_cli.py", "--input", str(cfg), "--out", str(out_md)],
    )
    assert promptfoo_main() == 0
    assert "Legacy providers detected: 1" in out_md.read_text(encoding="utf-8")
