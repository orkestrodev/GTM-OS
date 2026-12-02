# Email & Domain Deliverability Blueprint

## 1. Domain Isolation
| Zone | Domain | Purpose | Hosting |
| :--- | :--- | :--- | :--- |
| Primary (Warm) | `nexvalens.com` | Warm 1:1 intros, proposals, NDAs, invoices | Existing corporate mail |
| Transactional | `mail.nexvalens.com` | Cal.com confirmations, simulator PDF delivery | EU starter SMTP relay (e.g., Scaleway TEM) |
| Delivery (Air-Gapped) | `delivery@nexvalens.com` | Client NDAs, staging schemas, Tier 1/2 reports | Isolated from TwentyCRM & n8n |
| Cold Track 1 (TR) | `<lookalike-tr>.com` | Turkish mid-market cold 1:1 outreach | EU/Swiss hosted (Infomaniak / Mailbox.org) |
| Cold Track 2 (SaaS) | `<lookalike-sec>.com` | Displaced Promptfoo/LLM Guard cold outreach | EU/Swiss hosted (Infomaniak / Mailbox.org) |

## 2. Mandatory DNS Records
* **SPF:** Strict `v=spf1 include:<provider> -all` (stay `<=10` DNS lookups).
* **DKIM:** 2048-bit aligned DKIM selector enabled on every domain.
* **DMARC:** `v=DMARC1; p=reject; rua=mailto:<dmarc-digest>; fo=1` on `nexvalens.com`; `p=quarantine` during Days 1–21 warmup on secondary domains, then `p=reject`.
* **MTA-STS & TLS-RPT:** Enabled on `nexvalens.com`.

## 3. 14–21 Day Warmup & Sending Guardrails
* Ramp: Days 1–7 (`5/day`), Days 8–14 (`10/day`), Days 15–21 (`15/day`), steady state `<=15–25 emails/day/mailbox`.
* Plain text only: **zero open-tracking pixels, zero click-tracking rewrites, zero live simulator links in cold Touch 1**.
* Friday 5-minute smoke test: send 1 test email from each secondary domain to personal M365 and Gmail seeds; verify `>90%` primary inbox placement and `<2%` hard bounce rate.
