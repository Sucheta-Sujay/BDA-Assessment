CREATE DATABASE IF NOT EXISTS hr_analytics;
USE hr_analytics;

CREATE EXTERNAL TABLE IF NOT EXISTS employees_ext (
    emp_id INT,
    name STRING,
    dept STRING,
    role STRING,
    salary DOUBLE
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
TBLPROPERTIES ('skip.header.line.count'='1');

SELECT
    dept,
    COUNT(*) AS emp_count,
    ROUND(SUM(salary), 2) AS total_salary,
    ROUND(AVG(salary), 2) AS avg_salary,
    ROUND(MAX(salary), 2) AS max_salary
FROM employees_ext
GROUP BY dept
ORDER BY avg_salary DESC;
