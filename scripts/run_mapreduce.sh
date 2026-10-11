#!/usr/bin/env bash
set -euo pipefail

STREAMING_JAR=$(find "$HADOOP_HOME/share/hadoop/tools/lib" -maxdepth 1 -name 'hadoop-streaming-*.jar' | head -n 1)
if [[ -z "$STREAMING_JAR" ]]; then
  echo "ERROR: Hadoop streaming JAR not found."
  exit 1
fi

hdfs dfs -rm -r -f /data/healthcare/mapreduce_department_counts >/dev/null 2>&1 || true

hadoop jar "$STREAMING_JAR" \
  -D mapreduce.job.name=HealthcareLabDepartmentCount \
  -files /project/mapreduce/mapper.py,/project/mapreduce/reducer.py \
  -input /data/healthcare/raw/labs \
  -output /data/healthcare/mapreduce_department_counts \
  -mapper "python3 mapper.py" \
  -reducer "python3 reducer.py"

echo "MapReduce result:"
hdfs dfs -cat /data/healthcare/mapreduce_department_counts/part-00000
