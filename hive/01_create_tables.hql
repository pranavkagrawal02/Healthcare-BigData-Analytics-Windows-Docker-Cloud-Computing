CREATE DATABASE IF NOT EXISTS healthcare;
USE healthcare;

DROP TABLE IF EXISTS patients;
CREATE EXTERNAL TABLE patients (
  patient_id STRING,
  age INT,
  gender STRING,
  city STRING,
  blood_group STRING,
  chronic_condition STRING,
  registration_date DATE
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
  'separatorChar' = ',',
  'quoteChar' = '"',
  'escapeChar' = '\\'
)
STORED AS TEXTFILE
LOCATION 'hdfs:///data/healthcare/raw/patients'
TBLPROPERTIES ('skip.header.line.count'='1');

DROP TABLE IF EXISTS lab_results;
CREATE EXTERNAL TABLE lab_results (
  lab_id STRING,
  patient_id STRING,
  visit_id STRING,
  test_date DATE,
  department STRING,
  test_name STRING,
  result_value DOUBLE,
  unit STRING,
  ref_low DOUBLE,
  ref_high DOUBLE,
  flag STRING,
  turnaround_hours DOUBLE
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
  'separatorChar' = ',',
  'quoteChar' = '"',
  'escapeChar' = '\\'
)
STORED AS TEXTFILE
LOCATION 'hdfs:///data/healthcare/raw/labs'
TBLPROPERTIES ('skip.header.line.count'='1');

DROP TABLE IF EXISTS visits;
CREATE EXTERNAL TABLE visits (
  visit_id STRING,
  patient_id STRING,
  visit_date DATE,
  hospital_branch STRING,
  department STRING,
  doctor_type STRING,
  visit_type STRING,
  admission_status STRING,
  diagnosis_group STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
  'separatorChar' = ',',
  'quoteChar' = '"',
  'escapeChar' = '\\'
)
STORED AS TEXTFILE
LOCATION 'hdfs:///data/healthcare/raw/visits'
TBLPROPERTIES ('skip.header.line.count'='1');

SELECT 'Hive tables created' AS status;
SHOW TABLES;
