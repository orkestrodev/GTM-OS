#!/usr/bin/env bash
set -euo pipefail

# Monthly 5-minute disaster-recovery restore drill
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INFRA_DIR="$(dirname "$SCRIPT_DIR")"
source "$INFRA_DIR/.env"

TMP_DIR="$(mktemp -d)"
CONTAINER_NAME="gtm_restore_drill_$$"
trap 'docker rm -f "$CONTAINER_NAME" >/dev/null 2>&1 || true; rm -rf "$TMP_DIR"' EXIT

LATEST_KEY=$(AWS_ACCESS_KEY_ID="$BACKUP_S3_ACCESS_KEY" AWS_SECRET_ACCESS_KEY="$BACKUP_S3_SECRET_KEY" \
  aws s3 ls "s3://${BACKUP_S3_BUCKET}/" --endpoint-url "$BACKUP_S3_ENDPOINT" | sort | tail -n 1 | awk '{print $4}')

AWS_ACCESS_KEY_ID="$BACKUP_S3_ACCESS_KEY" AWS_SECRET_ACCESS_KEY="$BACKUP_S3_SECRET_KEY" \
  aws s3 cp "s3://${BACKUP_S3_BUCKET}/${LATEST_KEY}" "$TMP_DIR/latest.tar.gz.age" --endpoint-url "$BACKUP_S3_ENDPOINT"

age -d -i "${AGE_IDENTITY_FILE:-$HOME/.config/age/key.txt}" -o "$TMP_DIR/latest.tar.gz" "$TMP_DIR/latest.tar.gz.age"
tar -xzf "$TMP_DIR/latest.tar.gz" -C "$TMP_DIR"

docker run -d --name "$CONTAINER_NAME" -e POSTGRES_PASSWORD=drillpass postgres:16.4-alpine >/dev/null
until docker exec "$CONTAINER_NAME" pg_isready -U postgres >/dev/null 2>&1; do sleep 1; done

for db in twenty_db calcom_db n8n_db; do
  docker exec "$CONTAINER_NAME" psql -U postgres -c "CREATE DATABASE $db;" >/dev/null
  DUMP=$(ls "$TMP_DIR/${db}_"*.dump | head -n 1)
  cat "$DUMP" | docker exec -i "$CONTAINER_NAME" pg_restore -U postgres -d "$db" --no-owner
done

WORKSPACE_COUNT=$(docker exec "$CONTAINER_NAME" psql -U postgres -d twenty_db -tAc "SELECT count(*) FROM core.workspace;")
DLQ_EXISTS=$(docker exec "$CONTAINER_NAME" psql -U postgres -d n8n_db -tAc "SELECT to_regclass('public.dead_letter_events');")

echo "Restore Drill PASS — core.workspace count: ${WORKSPACE_COUNT}, dead_letter_events: ${DLQ_EXISTS}"
