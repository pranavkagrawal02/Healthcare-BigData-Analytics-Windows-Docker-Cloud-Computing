#!/usr/bin/env bash
set -euo pipefail

until hdfs dfs -ls /data/healthcare/raw/patients/patients.csv >/dev/null 2>&1; do
  echo "Waiting for HDFS data..."
  sleep 2
done

echo "Waiting for HiveServer2..."
for i in {1..30}; do
  if beeline -u 'jdbc:hive2://localhost:10000/default' -e 'show databases' >/dev/null 2>&1; then
    break
  fi
  if [[ "$i" -eq 30 ]]; then
    echo "ERROR: HiveServer2 did not become ready in time."
    exit 1
  fi
  sleep 2
done

beeline -u 'jdbc:hive2://localhost:10000/default' -f /project/hive/01_create_tables.hql
beeline -u 'jdbc:hive2://localhost:10000/default' -f /project/hive/02_analytics.hql
