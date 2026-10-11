#!/usr/bin/env bash
set -euo pipefail

# Spark master and worker must be running.
/opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  --deploy-mode client \
  --conf spark.sql.shuffle.partitions=8 \
  /project/spark/healthcare_analytics.py
