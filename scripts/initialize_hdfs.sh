#!/usr/bin/env bash
set -euo pipefail

echo "Waiting for HDFS..."
until hdfs dfs -ls / >/dev/null 2>&1; do
  sleep 2
done

echo "Creating HDFS folders..."
hdfs dfs -mkdir -p /data/healthcare/raw/patients
hdfs dfs -mkdir -p /data/healthcare/raw/labs
hdfs dfs -mkdir -p /data/healthcare/raw/visits
hdfs dfs -mkdir -p /data/healthcare/raw/clinical_notes
hdfs dfs -mkdir -p /data/healthcare/processed
hdfs dfs -mkdir -p /tmp/hive
hdfs dfs -mkdir -p /user/hive/warehouse
hdfs dfs -chmod -R 777 /data/healthcare /tmp/hive /user/hive/warehouse

echo "HDFS folders created:"
hdfs dfs -ls -R /data/healthcare
