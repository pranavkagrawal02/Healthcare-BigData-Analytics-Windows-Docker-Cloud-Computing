# Healthcare Dataset Data Dictionary

## patients.csv

| Column | Type | Meaning |
|---|---|---|
| patient_id | string | Synthetic unique patient identifier |
| age | integer | Synthetic patient age |
| gender | string | Synthetic gender category |
| city | string | Synthetic city |
| blood_group | string | Synthetic blood group |
| chronic_condition | string | Synthetic chronic-condition category |
| registration_date | date | Synthetic registration date |

## visits.csv

| Column | Type | Meaning |
|---|---|---|
| visit_id | string | Synthetic visit identifier |
| patient_id | string | Patient reference |
| visit_date | date | Visit date |
| hospital_branch | string | Synthetic hospital/branch |
| department | string | Hospital department |
| doctor_type | string | Synthetic doctor role |
| visit_type | string | OPD/Emergency/etc. |
| admission_status | string | Outpatient/Admitted/Day Care |
| diagnosis_group | string | Synthetic diagnosis category |

## lab_results.csv

| Column | Type | Meaning |
|---|---|---|
| lab_id | string | Synthetic laboratory result identifier |
| patient_id | string | Patient reference |
| visit_id | string | Visit reference |
| test_date | date | Date of test |
| department | string | Laboratory department |
| test_name | string | Laboratory test name |
| result_value | double | Numeric result |
| unit | string | Measurement unit |
| ref_low | double | Lower synthetic reference threshold |
| ref_high | double | Upper synthetic reference threshold |
| flag | string | NORMAL, LOW or HIGH |
| turnaround_hours | double | Synthetic processing turnaround time |

## clinical_notes.jsonl

Each line is a JSON object.

| Field | Type | Meaning |
|---|---|---|
| note_id | string | Synthetic note identifier |
| visit_id | string | Visit reference |
| note_date | string/date | Note date |
| department | string | Department |
| note_type | string | Type of note |
| language | string | English in this demo |
| text | string | Synthetic note text |
| metadata.author_role | string | Synthetic author role |
| metadata.source_system | string | HIS/LIS/EMR-style source label |
