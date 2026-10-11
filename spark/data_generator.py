#!/usr/bin/env python3
"""
Synthetic healthcare dataset generator for the BITS Big Data Systems assignment.

Default size is intentionally large enough to demonstrate a Big Data workflow:
  - 100,000 patients
  - 300,000 hospital visits
  - 1,000,000 lab result rows
  - 50,000 semi-structured clinical notes

The data is synthetic. Do NOT replace it with real patient records for a classroom demo.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import random
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

RANDOM_SEED = 5222026
CITIES = [
    "Delhi", "Mumbai", "Bengaluru", "Chennai", "Hyderabad", "Kolkata",
    "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Chandigarh", "Noida",
]
GENDERS = ["Female", "Male", "Other"]
BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
CONDITIONS = [
    "None", "Diabetes", "Hypertension", "Asthma", "CKD", "Thyroid",
    "Coronary Artery Disease", "COPD",
]
HOSPITALS = [
    "Central City Hospital", "North Care Hospital", "Metro General Hospital",
    "Sunrise Medical Center", "Green Valley Hospital",
]
VISIT_TYPES = ["OPD", "Emergency", "Follow-up", "Health Check"]
ADMISSION_STATUS = ["Outpatient", "Admitted", "Day Care"]
DIAGNOSIS_GROUPS = [
    "Respiratory", "Cardiac", "Gastrointestinal", "Endocrine", "Renal",
    "Infectious", "Orthopedic", "Neurological", "Routine Screening",
]

LAB_TESTS = [
    # department, test_name, unit, ref_low, ref_high, base_mean, base_sd
    ("Hematology", "Hemoglobin", "g/dL", 12.0, 17.0, 14.2, 1.3),
    ("Hematology", "WBC", "10^3/uL", 4.0, 11.0, 7.1, 1.5),
    ("Hematology", "Platelets", "10^3/uL", 150.0, 450.0, 280.0, 45.0),
    ("Biochemistry", "Fasting Glucose", "mg/dL", 70.0, 100.0, 86.0, 15.0),
    ("Biochemistry", "ALT", "U/L", 7.0, 56.0, 25.0, 10.0),
    ("Biochemistry", "AST", "U/L", 10.0, 40.0, 24.0, 8.0),
    ("Biochemistry", "Total Bilirubin", "mg/dL", 0.2, 1.2, 0.7, 0.25),
    ("Renal", "Creatinine", "mg/dL", 0.6, 1.3, 0.95, 0.18),
    ("Renal", "Urea", "mg/dL", 15.0, 45.0, 29.0, 8.0),
    ("Electrolytes", "Sodium", "mmol/L", 135.0, 145.0, 140.0, 2.4),
    ("Electrolytes", "Potassium", "mmol/L", 3.5, 5.1, 4.2, 0.35),
    ("Lipid", "Total Cholesterol", "mg/dL", 125.0, 200.0, 170.0, 25.0),
    ("Lipid", "LDL", "mg/dL", 50.0, 130.0, 92.0, 22.0),
    ("Lipid", "HDL", "mg/dL", 40.0, 80.0, 54.0, 10.0),
    ("Thyroid", "TSH", "mIU/L", 0.4, 4.0, 2.0, 0.7),
    ("Thyroid", "T3", "ng/mL", 0.8, 2.0, 1.25, 0.22),
]

NOTE_TEMPLATES = [
    "Patient presented for routine review; vitals stable. Continue planned follow-up.",
    "Patient reported fatigue and mild discomfort. Laboratory investigation requested.",
    "Follow-up visit for chronic condition management. Medication adherence reviewed.",
    "Emergency presentation with acute symptoms. Investigations initiated.",
    "Preventive health check completed. Lifestyle counselling documented.",
    "Patient referred for specialist evaluation based on prior clinical findings.",
]


def random_date(rng: random.Random, start: date, end: date) -> date:
    days = (end - start).days
    return start + timedelta(days=rng.randint(0, days))


def make_result(rng: random.Random, low: float, high: float, mean: float, sd: float) -> tuple[float, str]:
    # Most values remain near the reference range; a controlled minority are abnormal.
    roll = rng.random()
    if roll < 0.08:
        # High abnormal
        value = high + abs(rng.gauss(sd * 1.5, sd * 0.6))
    elif roll < 0.14:
        # Low abnormal
        value = max(0.01, low - abs(rng.gauss(sd * 1.5, sd * 0.6)))
    else:
        value = rng.gauss(mean, sd)
    if value < low:
        flag = "LOW"
    elif value > high:
        flag = "HIGH"
    else:
        flag = "NORMAL"
    return round(value, 2), flag


def write_csv(path: Path, header: list[str], rows, expected_count: int | None = None) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(header)
        for row in rows:
            writer.writerow(row)
            count += 1
    if expected_count is not None and count != expected_count:
        raise RuntimeError(f"{path.name}: wrote {count}, expected {expected_count}")
    return count


def generate_patients(out: Path, n: int, rng: random.Random, start: date, end: date) -> None:
    header = ["patient_id", "age", "gender", "city", "blood_group", "chronic_condition", "registration_date"]

    def rows():
        for i in range(1, n + 1):
            yield [
                f"P{i:07d}",
                rng.randint(1, 95),
                rng.choice(GENDERS),
                rng.choice(CITIES),
                rng.choice(BLOOD_GROUPS),
                rng.choices(CONDITIONS, weights=[38, 14, 14, 7, 5, 8, 7, 7], k=1)[0],
                random_date(rng, start, end).isoformat(),
            ]

    print(f"Generating {n:,} patients...")
    write_csv(out / "patients.csv", header, rows(), n)


def generate_visits(out: Path, patient_count: int, n: int, rng: random.Random, start: date, end: date) -> list[str]:
    header = [
        "visit_id", "patient_id", "visit_date", "hospital_branch", "department",
        "doctor_type", "visit_type", "admission_status", "diagnosis_group",
    ]
    departments = ["General Medicine", "Cardiology", "Endocrinology", "Nephrology", "Pulmonology", "Emergency", "Orthopedics"]
    doctor_types = ["Consultant", "Resident", "Specialist", "Medical Officer"]
    visit_ids: list[str] = []

    def rows():
        for i in range(1, n + 1):
            visit_id = f"V{i:08d}"
            visit_ids.append(visit_id)
            yield [
                visit_id,
                f"P{rng.randint(1, patient_count):07d}",
                random_date(rng, start, end).isoformat(),
                rng.choice(HOSPITALS),
                rng.choice(departments),
                rng.choice(doctor_types),
                rng.choice(VISIT_TYPES),
                rng.choice(ADMISSION_STATUS),
                rng.choice(DIAGNOSIS_GROUPS),
            ]

    print(f"Generating {n:,} visits...")
    write_csv(out / "visits.csv", header, rows(), n)
    return visit_ids


def generate_labs(out: Path, patient_count: int, visit_ids: list[str], n: int, rng: random.Random, start: date, end: date) -> None:
    header = [
        "lab_id", "patient_id", "visit_id", "test_date", "department", "test_name",
        "result_value", "unit", "ref_low", "ref_high", "flag", "turnaround_hours",
    ]

    def rows():
        for i in range(1, n + 1):
            department, test_name, unit, low, high, mean, sd = rng.choice(LAB_TESTS)
            value, flag = make_result(rng, low, high, mean, sd)
            yield [
                f"L{i:09d}",
                f"P{rng.randint(1, patient_count):07d}",
                rng.choice(visit_ids),
                random_date(rng, start, end).isoformat(),
                department,
                test_name,
                value,
                unit,
                low,
                high,
                flag,
                round(max(0.2, rng.expovariate(1 / 5.5)), 2),
            ]

    print(f"Generating {n:,} lab results...")
    write_csv(out / "lab_results.csv", header, rows(), n)


def generate_notes(out: Path, visit_ids: list[str], n: int, rng: random.Random, start: date, end: date) -> None:
    path = out / "clinical_notes.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    departments = ["General Medicine", "Cardiology", "Endocrinology", "Emergency", "Pulmonology"]
    print(f"Generating {n:,} semi-structured clinical notes...")
    with path.open("w", encoding="utf-8") as fh:
        for i in range(1, n + 1):
            obj = {
                "note_id": f"N{i:08d}",
                "visit_id": rng.choice(visit_ids),
                "note_date": random_date(rng, start, end).isoformat(),
                "department": rng.choice(departments),
                "note_type": rng.choice(["Progress Note", "Nursing Note", "Discharge Summary", "Referral Note"]),
                "language": "English",
                "text": rng.choice(NOTE_TEMPLATES),
                "metadata": {
                    "author_role": rng.choice(["Doctor", "Nurse", "Technician"]),
                    "source_system": rng.choice(["HIS", "LIS", "EMR"]),
                },
            }
            fh.write(json.dumps(obj) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate synthetic healthcare Big Data records")
    parser.add_argument("--patients", type=int, default=100_000)
    parser.add_argument("--visits", type=int, default=300_000)
    parser.add_argument("--labs", type=int, default=1_000_000)
    parser.add_argument("--notes", type=int, default=50_000)
    parser.add_argument("--seed", type=int, default=RANDOM_SEED)
    parser.add_argument("--output", default="/project/data")
    args = parser.parse_args()

    if min(args.patients, args.visits, args.labs, args.notes) < 1:
        parser.error("All record counts must be at least 1")

    output = Path(args.output)
    rng = random.Random(args.seed)
    start = date(2024, 1, 1)
    end = date(2026, 8, 31)

    generate_patients(output, args.patients, rng, start, end)
    visit_ids = generate_visits(output, args.patients, args.visits, rng, start, end)
    generate_labs(output, args.patients, visit_ids, args.labs, rng, start, end)
    generate_notes(output, visit_ids, args.notes, rng, start, end)

    print("\nDone. Generated files:")
    for p in sorted(output.glob("*")):
        if p.is_file():
            print(f"  {p.name:20s} {p.stat().st_size / (1024 * 1024):8.2f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
