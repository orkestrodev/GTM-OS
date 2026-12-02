#!/usr/bin/env bash
set -euo pipefail

# Nightly 03:00 UTC encrypted off-box backup for twenty_db, calcom_db, n8n_db
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INFRA_DIR="$(dirname "$SCRIPT_DIR")"
source "$INFRA_DIR/.env"

STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

for db in twenty_db calcom_db n8n_db; do
  DUMP_FILE="$TMP_DIR/${db}_${STAMP}.dump"
  docker compose -f "$INFRA_DIR/docker-compose.yml" exec -T postgres \
    pg_dump -U postgres -Fc "$db" > "$DUMP_FILE"
  SIZE=$(stat -c%s "$DUMP_FILE")
  if [ "$SIZE" -le 51200 ]; then
    echo "ERROR: $DUMP_FILE size ($SIZE bytes) <= 50 KB" >&2
    exit 1
  fi
done

tar -czf "$TMP_DIR/configs_${STAMP}.tar.gz" -C "$INFRA_DIR" docker-compose.yml caddy/Caddyfile
ARCHIVE="$TMP_DIR/gtm_backup_${STAMP}.tar.gz"
tar -czf "$ARCHIVE" -C "$TMP_DIR" ./*.dump "configs_${STAMP}.tar.gz"

age -r "$AGE_PUBLIC_KEY" -o "${ARCHIVE}.age" "$ARCHIVE"

# Upload to Türkiye-resident S3-compatible off-box storage (30-day lifecycle on bucket)
AWS_ACCESS_KEY_ID="$BACKUP_S3_ACCESS_KEY" \
AWS_SECRET_ACCESS_KEY="$BACKUP_S3_SECRET_KEY" \
aws s3 cp "${ARCHIVE}.age" "s3://${BACKUP_S3_BUCKET}/gtm_backup_${STAMP}.tar.gz.age" \
  --endpoint-url "$BACKUP_S3_ENDPOINT"

curl -fsS -m 10 --retry 3 "$HEALTHCHECKS_BACKUP_URL" >/dev/null
echo "Backup completed and verified: gtm_backup_${STAMP}.tar.gz.age"
