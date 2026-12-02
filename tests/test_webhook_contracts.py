import json
from pathlib import Path

import jsonschema
import pytest

WEBHOOK_SCHEMA = Path("integrations/simulator/webhook_v1_contract.json")
N8N_DIR = Path("workflows/n8n")


def test_webhook_v1_contract_valid_and_rejects_honeypot():
    schema = json.loads(WEBHOOK_SCHEMA.read_text(encoding="utf-8"))
    valid_payload = {
        "event_id": "evt_0123456789abcdef",
        "session_id": "sess_01234567",
        "sim_token": "0123456789abcdef0123456789abcdef",
        "scenarios_run": ["sql_mcp_block", "audit_log_inspect"],
        "attack_runs_count": 2,
        "framework_selected": "KVKK",
        "canary": False,
        "honeypot": "",
    }
    jsonschema.validate(instance=valid_payload, schema=schema)

    bot_payload = {**valid_payload, "honeypot": "spam-bot"}
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(instance=bot_payload, schema=schema)


def test_n8n_workflows_bind_error_dlq():
    for wf_name in ("wf-01-intake.json", "wf-02-credit-alerts.json", "wf-03-friday-kpi.json"):
        wf = json.loads((N8N_DIR / wf_name).read_text(encoding="utf-8"))
        assert wf["settings"]["errorWorkflow"] == "wf-00-error-dlq"
