USE healthcare;

SELECT COUNT(*) AS total_lab_tests FROM lab_results;

SELECT department,
       COUNT(*) AS lab_tests,
       COUNT(DISTINCT patient_id) AS unique_patients,
       SUM(CASE WHEN flag <> 'NORMAL' THEN 1 ELSE 0 END) AS abnormal_tests,
       ROUND(100.0 * SUM(CASE WHEN flag <> 'NORMAL' THEN 1 ELSE 0 END) / COUNT(*), 2) AS abnormal_rate_pct
FROM lab_results
GROUP BY department
ORDER BY lab_tests DESC;

SELECT test_name,
       unit,
       COUNT(*) AS test_count,
       ROUND(AVG(result_value), 2) AS avg_result,
       ROUND(AVG(turnaround_hours), 2) AS avg_tat_hours
FROM lab_results
GROUP BY test_name, unit
ORDER BY test_count DESC
LIMIT 15;

SELECT date_format(test_date, 'yyyy-MM') AS month,
       COUNT(*) AS lab_tests
FROM lab_results
GROUP BY date_format(test_date, 'yyyy-MM')
ORDER BY month;

SELECT flag, COUNT(*) AS count
FROM lab_results
GROUP BY flag
ORDER BY count DESC;
