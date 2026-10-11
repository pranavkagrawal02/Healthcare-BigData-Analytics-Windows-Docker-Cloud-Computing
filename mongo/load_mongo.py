#!/usr/bin/env python3
"""Load selected healthcare entities and analytics alerts into MongoDB."""

from __future__ import annotations

import csv
import os
import time
from pathlib import Path
from typing import Any

from pymongo import MongoClient, UpdateOne

DATA_DIR = Path("/project/data")
RESULTS_DIR = Path("/project/results")
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("MONGO_DB", "healthcare")


def connect() -> MongoClient:
    last_error: Exception | None = None
    for _ in range(30):
        try:
            client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)
            client.admin.command("ping")
            return client
        except Exception as exc:  # pragma: no cover - connection timing varies
            last_error = exc
            time.sleep(2)
    raise RuntimeError(f"Could not connect to MongoDB: {last_error}")


def load_patients(db) -> int:
    path = DATA_DIR / "patients.csv"
    collection = db["patients"]
    collection.drop()

    batch: list[dict[str, Any]] = []
    inserted = 0
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            doc = {
                "patient_id": row["patient_id"],
                "age": int(row["age"]),
                "gender": row["gender"],
                "city": row["city"],
                "blood_group": row["blood_group"],
                "chronic_condition": row["chronic_condition"],
                "registration_date": row["registration_date"],
            }
            batch.append(doc)
            if len(batch) >= 2000:
                collection.insert_many(batch, ordered=False)
                inserted += len(batch)
                batch.clear()
    if batch:
        collection.insert_many(batch, ordered=False)
        inserted += len(batch)

    collection.create_index("patient_id", unique=True)
    collection.create_index("chronic_condition")
    collection.create_index("city")
    return inserted


def load_alerts(db) -> int:
    path = RESULTS_DIR / "high_risk_patients.csv"
    collection = db["analytics_alerts"]
    collection.drop()
    if not path.exists():
        return 0

    batch: list[dict[str, Any]] = []
    inserted = 0
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            doc = {
                "patient_id": row["patient_id"],
                "abnormal_test_count": int(row["abnormal_test_count"]),
                "high_count": int(row["high_count"]),
                "low_count": int(row["low_count"]),
                "age": int(row["age"]) if row.get("age") else None,
                "gender": row.get("gender"),
                "city": row.get("city"),
                "chronic_condition": row.get("chronic_condition"),
                "source": "PySpark analytics output",
            }
            batch.append(doc)
            if len(batch) >= 1000:
                collection.insert_many(batch, ordered=False)
                inserted += len(batch)
                batch.clear()
    if batch:
        collection.insert_many(batch, ordered=False)
        inserted += len(batch)

    collection.create_index("patient_id")
    collection.create_index("abnormal_test_count")
    return inserted


def main() -> None:
    client = connect()
    db = client[DB_NAME]
    patient_count = load_patients(db)
    alert_count = load_alerts(db)
    print(f"MongoDB database : {DB_NAME}")
    print(f"patients         : {patient_count:,}")
    print(f"analytics_alerts : {alert_count:,}")
    print("Example query:")
    print('  db.patients.find({chronic_condition: "Diabetes"}).limit(3)')
    client.close()


if __name__ == "__main__":
    main()
