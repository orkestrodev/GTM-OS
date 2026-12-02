#!/usr/bin/env bash
set -euo pipefail

# Nightly n8n workflow export to prevent UI drift from Git
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INFRA_DIR="$(dirname "$SCRIPT_DIR")"
REPO_DIR="$(dirname "$INFRA_DIR")"
source "$INFRA_DIR/.env"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

docker compose -f "$INFRA_DIR/docker-compose.yml" exec -T n8n \
  n8n export:workflow --all --separate --output=/tmp/n8n_export >/dev/null
docker cp "$(docker compose -f "$INFRA_DIR/docker-compose.yml" ps -q n8n):/tmp/n8n_export/." "$TMP_DIR/"

if ! diff -rq "$TMP_DIR" "$REPO_DIR/workflows/n8n" >/dev/null 2>&1; then
  curl -fsS -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
    -d "chat_id=${TELEGRAM_CHAT_ID}" \
    --data-urlencode "text=⚠️ n8n workflow drift detected vs workflows/n8n/. Review and commit." >/dev/null
fi
