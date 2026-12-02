import json
from pathlib import Path

import httpx
import pytest

from crm.scripts.apply_schema import apply_schema, diff_fields
from crm.scripts.apply_schema import main as apply_schema_main
from crm.scripts.import_accounts import (
    compute_frozen_eur,
    import_csv,
    merge_preserving_human_fields,
    normalize_domain,
    normalize_email,
    validate_row,
)
from crm.scripts.import_accounts import main as import_accounts_main


def test_diff_fields_idempotent_and_blocks_destructive():
    desired = {"Company": [{"name": "phase_cohort"}, {"name": "sim_token"}]}
    existing = {"Company": {"phase_cohort", "deprecated_old"}}
    to_create, destructive = diff_fields(desired, existing)
    assert [f["name"] for _, f in to_create] == ["sim_token"]
    assert destructive == []

    _, destructive_bad = diff_fields(desired, {"Company": {"phase_cohort", "legacy_field"}})
    assert destructive_bad == [("Company", "legacy_field")]


def test_merge_preserves_human_fields_and_monotonic_suppression():
    existing = {
        "notes": "CISO met at Istanbul summit",
        "first_touch_source": "CoFounder_Intro",
        "contact_consent_status": "do_not_contact",
        "email_status": "Bounced",
    }
    incoming = {
        "notes": "Overwritten note",
        "first_touch_source": "Direct_Cold",
        "contact_consent_status": "active",
        "email_status": "Verified",
        "domain": "example.com",
    }
    merged = merge_preserving_human_fields(existing, incoming)
    assert merged["notes"] == "CISO met at Istanbul summit"
    assert merged["first_touch_source"] == "CoFounder_Intro"
    assert merged["contact_consent_status"] == "do_not_contact"
    assert merged["email_status"] == "Bounced"
    assert merged["domain"] == "example.com"


def test_frozen_eur_and_normalization():
    assert compute_frozen_eur(10000.0, 0.028) == 280.0
    with pytest.raises(ValueError):
        compute_frozen_eur(-5.0, 1.0)
    assert normalize_domain("https://Acme.COM/about") == "acme.com"
    assert normalize_email("  CTO@Acme.com ") == "cto@acme.com"


def test_validate_row_requires_provenance():
    with pytest.raises(ValueError, match="source_provenance"):
        validate_row(
            {
                "domain": "acme.com",
                "phase_cohort": "Phase1_TR_MidMarket",
                "workweek_profile": "MON_FRI",
                "email": "cto@acme.com",
                "data_regime": "KVKK",
                "lawful_basis": "legitimate_interest",
                "source_provenance": "",
            }
        )


def test_apply_schema_dry_run_apply_and_cli(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    schema_file = tmp_path / "schema.json"
    schema_file.write_text(
        json.dumps({"objects": {"Company": [{"name": "phase_cohort"}]}}),
        encoding="utf-8",
    )

    calls: list[tuple[str, str]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append((request.method, request.url.path))
        if request.url.path == "/rest/metadata/objects":
            return httpx.Response(
                200,
                json={"data": [{"nameSingular": "Company", "fields": []}]},
            )
        if request.url.path == "/rest/companies" and request.method == "GET":
            return httpx.Response(200, json={"data": []})
        return httpx.Response(201, json={"data": {"id": "1"}})

    transport = httpx.MockTransport(handler)
    orig_client = httpx.Client

    def mock_client(*args, **kwargs):
        kwargs["transport"] = transport
        return orig_client(*args, **kwargs)

    monkeypatch.setattr(httpx, "Client", mock_client)

    assert apply_schema(schema_file, "https://crm.internal", "tok", dry_run=True) == 0
    assert apply_schema(schema_file, "https://crm.internal", "tok", dry_run=False) == 0
    assert ("POST", "/rest/metadata/fields") in calls
    assert ("POST", "/rest/companies") in calls

    monkeypatch.setattr(
        "sys.argv",
        ["apply_schema.py", "--config", str(schema_file), "--dry-run"],
    )
    assert apply_schema_main() == 0


def test_import_csv_dry_run_apply_and_cli(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    csv_file = tmp_path / "accounts.csv"
    csv_file.write_text(
        "domain,company_name,phase_cohort,workweek_profile,email,data_regime,lawful_basis,source_provenance\n"
        "acme.com,Acme,Phase1_TR_MidMarket,MON_FRI,cto@acme.com,KVKK,legitimate_interest,https://acme.com/about\n",
        encoding="utf-8",
    )

    posts: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        posts.append(request.url.path)
        return httpx.Response(201, json={"data": {"id": "1"}})

    transport = httpx.MockTransport(handler)
    orig_client = httpx.Client

    def mock_client(*args, **kwargs):
        kwargs["transport"] = transport
        return orig_client(*args, **kwargs)

    monkeypatch.setattr(httpx, "Client", mock_client)

    assert import_csv(csv_file, "https://crm.internal", "tok", dry_run=True) == 0
    assert import_csv(csv_file, "https://crm.internal", "tok", dry_run=False) == 0
    assert posts == ["/rest/companies", "/rest/people"]

    monkeypatch.setattr(
        "sys.argv",
        ["import_accounts.py", "--file", str(csv_file), "--dry-run"],
    )
    assert import_accounts_main() == 0
