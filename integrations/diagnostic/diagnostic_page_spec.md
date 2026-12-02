# External `nexvalens.com` Simulator & `/diagnostic` Integration Spec

* **Edge Rewrite:** `nexvalens.com` edge proxy forwards `POST /api/sim-event` to Caddy on the Türkiye VPS and enforces `20 req/min/IP` rate limiting + Cloudflare Turnstile.
* **Threat-First Entry:** 3 flows (`sql_mcp_block`, `llm_rag_redteam`, `audit_log_inspect`), zero third-party cookies, zero prompt retention, `$25/day` live LLM spend cap.
* **Stateful `/diagnostic` Handoff:** After `>=2` runs, show a non-blocking bottom bar linking to `nexvalens.com/diagnostic?scenarios=...&framework=...&ref=<sim_token>`, embedding self-hosted Cal.com (`book.nexvalens.com`), above-the-fold sovereignty trust strip + Mutual NDA PDF link, max 3 required fields + optional colleague email, and synchronous `mailto:diagnostic@nexvalens.com` fallback.
