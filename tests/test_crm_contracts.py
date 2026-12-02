import pytest

from crm.scripts.apply_schema import diff_fields
from crm.scripts.import_accounts import (
    compute_frozen_eur,
    merge_preserving_human_fields,
    normalize_domain,
    normalize_email,
    validate_row,
)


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
