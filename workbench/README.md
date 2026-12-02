# Local Operator Workbench (`workbench/`)

## 1. Fail-Closed Local ASGard Proxy for Claude Code
Route local Claude Code requests through the local NexValens ASGard proxy configured with `workbench/asgard/claude_code_proxy_policy.yaml`. If ASGard is down, Claude Code fails closed.
*Week-1 Fallback:* If Anthropic SSE streaming compatibility in local ASGard is not resolved by end of Week 1, pause Claude Code GTM drafting and run manual company research until resolved.

## 2. Friday 60-Minute Public Company-Signal Batch
Run `workbench/scripts/public_signal_collector.py` strictly against public company URLs (never LinkedIn profiles or personal emails). Curate decision-maker contacts manually and verify emails via `workbench/scripts/verify_emails_batch.py` (`<2%` bounce gate).

## Subdirectories & Boundaries
- `scripts`: [./scripts/README.md](./scripts/README.md) - Local CLIs for public signal collection, email bounce-gate verification, Promptfoo blind-spot diffs, and sandbox token generation.

