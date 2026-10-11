#!/usr/bin/env python3
"""
Healthcare Big Data Analytics using PySpark.

Reads structured lab/visit/patient data from HDFS, performs transformations and
aggregations, writes processed data back to HDFS, and creates small CSV outputs
for the Streamlit dashboard.
"""

from __future__ import annotations

import glob
import os
import shutil
from pathlib import Path

from pyspark.sql import SparkSession, functions as F, types as T

HDFS_RAW = "hdfs:///data/healthcare/raw"
HDFS_PROCESSED = "hdfs:///data/healthcare/processed"
LOCAL_RESULTS = Path("/project/results")


def write_single_csv(df, name: str) -> None:
    """Write one human-friendly CSV into the shared results directory."""
    target = LOCAL_RESULTS / name
    temp_dir = LOCAL_RESULTS / f"._tmp_{name}"
    if temp_dir.exists():
        shutil.rmtree(temp_dir)
    if target.exists():
        target.unlink()

    (
        df.coalesce(1)
        .write.mode("overwrite")
        .option("header", "true")
        .csv(str(temp_dir))
    )

    parts = glob.glob(str(temp_dir / "part-*.csv"))
    if not parts:
        raise RuntimeError(f"Spark did not create a CSV part for {name}")
    shutil.move(parts[0], target)
    shutil.rmtree(temp_dir)


def main() -> None:
    spark = (
        SparkSession.builder
        .appName("HealthcareBigDataAnalytics")
        .config("spark.sql.shuffle.partitions", "8")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("WARN")

    LOCAL_RESULTS.mkdir(parents=True, exist_ok=True)

    patient_schema = T.StructType([
        T.StructField("patient_id", T.StringType(), False),
        T.StructField("age", T.IntegerType(), True),
        T.StructField("gender", T.StringType(), True),
        T.StructField("city", T.StringType(), True),
        T.StructField("blood_group", T.StringType(), True),
        T.StructField("chronic_condition", T.StringType(), True),
        T.StructField("registration_date", T.DateType(), True),
    ])

    lab_schema = T.StructType([
        T.StructField("lab_id", T.StringType(), False),
        T.StructField("patient_id", T.StringType(), True),
        T.StructField("visit_id", T.StringType(), True),
        T.StructField("test_date", T.DateType(), True),
        T.StructField("department", T.StringType(), True),
        T.StructField("test_name", T.StringType(), True),
        T.StructField("result_value", T.DoubleType(), True),
        T.StructField("unit", T.StringType(), True),
        T.StructField("ref_low", T.DoubleType(), True),
        T.StructField("ref_high", T.DoubleType(), True),
        T.StructField("flag", T.StringType(), True),
        T.StructField("turnaround_hours", T.DoubleType(), True),
    ])

    visit_schema = T.StructType([
        T.StructField("visit_id", T.StringType(), False),
        T.StructField("patient_id", T.StringType(), True),
        T.StructField("visit_date", T.DateType(), True),
        T.StructField("hospital_branch", T.StringType(), True),
        T.StructField("department", T.StringType(), True),
        T.StructField("doctor_type", T.StringType(), True),
        T.StructField("visit_type", T.StringType(), True),
        T.StructField("admission_status", T.StringType(), True),
        T.StructField("diagnosis_group", T.StringType(), True),
    ])

    patients = spark.read.option("header", True).schema(patient_schema).csv(f"{HDFS_RAW}/patients")
    labs = spark.read.option("header", True).schema(lab_schema).csv(f"{HDFS_RAW}/labs")
    visits = spark.read.option("header", True).schema(visit_schema).csv(f"{HDFS_RAW}/visits")

    # Data quality: remove duplicates and rows missing key fields.
    labs_clean = (
        labs.dropDuplicates(["lab_id"])
        .dropna(subset=["lab_id", "patient_id", "test_date", "department", "test_name", "result_value"])
        .withColumn(
            "calculated_flag",
            F.when(F.col("result_value") < F.col("ref_low"), F.lit("LOW"))
             .when(F.col("result_value") > F.col("ref_high"), F.lit("HIGH"))
             .otherwise(F.lit("NORMAL")),
        )
    )

    total_labs = labs_clean.count()
    unique_patients = labs_clean.select("patient_id").distinct().count()
    abnormal_count = labs_clean.filter(F.col("calculated_flag") != "NORMAL").count()
    abnormal_rate = (abnormal_count / total_labs * 100.0) if total_labs else 0.0
    avg_tat = labs_clean.select(F.avg("turnaround_hours")).first()[0] or 0.0

    kpis = spark.createDataFrame([
        (int(total_labs), int(unique_patients), int(abnormal_count), float(abnormal_rate), float(avg_tat))
    ], ["total_lab_tests", "unique_patients", "abnormal_tests", "abnormal_rate_pct", "avg_turnaround_hours"])
    write_single_csv(kpis, "kpis.csv")
    kpis.write.mode("overwrite").parquet(f"{HDFS_PROCESSED}/kpis")

    department_summary = (
        labs_clean.groupBy("department")
        .agg(
            F.count("*").alias("lab_tests"),
            F.countDistinct("patient_id").alias("unique_patients"),
            F.sum(F.when(F.col("calculated_flag") != "NORMAL", 1).otherwise(0)).alias("abnormal_tests"),
            F.round(F.avg("turnaround_hours"), 2).alias("avg_turnaround_hours"),
        )
        .withColumn("abnormal_rate_pct", F.round(F.col("abnormal_tests") / F.col("lab_tests") * 100, 2))
        .orderBy(F.desc("lab_tests"))
    )
    department_summary.write.mode("overwrite").parquet(f"{HDFS_PROCESSED}/department_summary")
    write_single_csv(department_summary, "department_summary.csv")

    monthly_volume = (
        labs_clean.withColumn("month", F.date_format("test_date", "yyyy-MM"))
        .groupBy("month")
        .agg(F.count("*").alias("lab_tests"))
        .orderBy("month")
    )
    monthly_volume.write.mode("overwrite").parquet(f"{HDFS_PROCESSED}/monthly_volume")
    write_single_csv(monthly_volume, "monthly_volume.csv")

    test_summary = (
        labs_clean.groupBy("test_name", "unit")
        .agg(
            F.count("*").alias("test_count"),
            F.sum(F.when(F.col("calculated_flag") != "NORMAL", 1).otherwise(0)).alias("abnormal_count"),
            F.round(F.avg("result_value"), 2).alias("average_result"),
        )
        .orderBy(F.desc("test_count"))
        .limit(15)
    )
    write_single_csv(test_summary, "top_tests.csv")

    flag_summary = (
        labs_clean.groupBy("calculated_flag")
        .agg(F.count("*").alias("count"))
        .orderBy(F.desc("count"))
    )
    write_single_csv(flag_summary, "flag_summary.csv")

    # Patient-level alert candidates. This is analytics for the classroom demo,
    # not a clinical decision system.
    high_risk = (
        labs_clean.filter(F.col("calculated_flag") != "NORMAL")
        .groupBy("patient_id")
        .agg(
            F.count("*").alias("abnormal_test_count"),
            F.sum(F.when(F.col("calculated_flag") == "HIGH", 1).otherwise(0)).alias("high_count"),
            F.sum(F.when(F.col("calculated_flag") == "LOW", 1).otherwise(0)).alias("low_count"),
        )
        .join(patients.select("patient_id", "age", "gender", "city", "chronic_condition"), "patient_id", "left")
        .orderBy(F.desc("abnormal_test_count"), F.desc("high_count"))
        .limit(100)
    )
    write_single_csv(high_risk, "high_risk_patients.csv")
    high_risk.write.mode("overwrite").parquet(f"{HDFS_PROCESSED}/high_risk_patients")

    # Demonstrate semi-structured JSON data (clinical notes).
    notes = spark.read.json(f"{HDFS_RAW}/clinical_notes")
    note_summary = (
        notes.groupBy("department")
        .agg(F.count("*").alias("clinical_notes"))
        .orderBy(F.desc("clinical_notes"))
    )
    write_single_csv(note_summary, "clinical_notes_summary.csv")

    print("=== HEALTHCARE BIG DATA KPIs ===")
    print(f"Total lab tests       : {total_labs:,}")
    print(f"Unique patients       : {unique_patients:,}")
    print(f"Abnormal test records : {abnormal_count:,}")
    print(f"Abnormal rate         : {abnormal_rate:.2f}%")
    print(f"Average TAT           : {avg_tat:.2f} hours")
    print("Processed datasets written to HDFS under:")
    print(f"  {HDFS_PROCESSED}")

    spark.stop()


if __name__ == "__main__":
    main()
