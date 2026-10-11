#!/usr/bin/env bash
set -euo pipefail

echo "=== Docker services ==="
# Run this from the host as: docker compose ps

echo "=== HDFS ==="
docker compose exec namenode hdfs dfsadmin -report || true

echo "=== YARN ==="
docker compose exec resourcemanager yarn node -list || true

echo "=== Spark ==="
curl -fsS http://localhost:8080/ >/dev/null && echo "Spark Master UI: OK" || echo "Spark Master UI: NOT READY"
echo "=== MongoDB ==="
docker compose exec mongodb mongosh --quiet --eval "db.adminCommand({ping:1})" || true
