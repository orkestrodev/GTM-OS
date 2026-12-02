#!/usr/bin/env bash
set -euo pipefail

# 15-minute host watchdog: disk >80%, OOM events, or exited containers -> Telegram alert
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INFRA_DIR="$(dirname "$SCRIPT_DIR")"
source "$INFRA_DIR/.env"

ALERTS=()

DISK_PCT=$(df / --output=pcent | tail -n 1 | tr -dc '0-9')
if [ "$DISK_PCT" -gt 80 ]; then
  ALERTS+=("Disk usage at ${DISK_PCT}% (>80%)")
fi

OOM_COUNT=$(journalctl -k --since "15 minutes ago" 2>/dev/null | grep -ci "Out of memory" || true)
if [ "$OOM_COUNT" -gt 0 ]; then
  ALERTS+=("Detected ${OOM_COUNT} kernel OOM event(s) in last 15m")
fi

EXITED=$(docker ps -a --filter "status=exited" --filter "status=restarting" --format "{{.Names}}" | tr '\n' ',' | sed 's/,$//')
if [ -n "$EXITED" ]; then
  ALERTS+=("Stopped/restarting containers: ${EXITED}")
fi

if [ ${#ALERTS[@]} -gt 0 ]; then
  MSG="🚨 GTM-OS Host Alert: $(IFS='; '; echo "${ALERTS[*]}")"
  curl -fsS -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
    -d "chat_id=${TELEGRAM_CHAT_ID}" \
    --data-urlencode "text=${MSG}" >/dev/null
fi
