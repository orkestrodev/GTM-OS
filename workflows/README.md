# n8n Workflows & Rollback Runbook (`workflows/`)

## Hard Rules
1. **3-Workflow Cap:** Maximum 3 business workflows (`wf-01-intake`, `wf-02-credit-alerts`, `wf-03-friday-kpi`) plus 1 global Error Workflow (`wf-00-error-dlq`).
2. **Safe Editing (`v1 -> v2`):** Never edit a live workflow in-place. Duplicate `v1 -> v2`, test against synthetic `TestCorp`, cut over trigger, and keep `v1` inactive for 7 days.
3. **Rollback:**
   ```bash
   git checkout <tag> -- workflows/n8n/
   docker compose -f infra/docker-compose.yml exec -T n8n \
     n8n import:workflow --input=/workflows/wf-01-intake.json
   ```
