#!/usr/bin/env bash
set -euo pipefail

hdfs dfs -mkdir -p /data/healthcare/raw/patients /data/healthcare/raw/labs /data/healthcare/raw/visits /data/healthcare/raw/clinical_notes

for file in patients.csv lab_results.csv visits.csv clinical_notes.jsonl; do
  if [[ ! -f "/project/data/$file" ]]; then
    echo "ERROR: /project/data/$file not found. Generate the dataset first."
    exit 1
  fi
done

# Replace previous files so the demo can be rerun cleanly.
hdfs dfs -rm -f /data/healthcare/raw/patients/patients.csv || true
hdfs dfs -rm -f /data/healthcare/raw/labs/lab_results.csv || true
hdfs dfs -rm -f /data/healthcare/raw/visits/visits.csv || true
hdfs dfs -rm -f /data/healthcare/raw/clinical_notes/clinical_notes.jsonl || true

hdfs dfs -put /project/data/patients.csv /data/healthcare/raw/patients/
hdfs dfs -put /project/data/lab_results.csv /data/healthcare/raw/labs/
hdfs dfs -put /project/data/visits.csv /data/healthcare/raw/visits/
hdfs dfs -put /project/data/clinical_notes.jsonl /data/healthcare/raw/clinical_notes/

echo "HDFS raw data loaded:"
hdfs dfs -du -h /data/healthcare/raw
