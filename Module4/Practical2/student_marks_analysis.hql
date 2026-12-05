CREATE DATABASE IF NOT EXISTS academic_hive;
USE academic_hive;

CREATE EXTERNAL TABLE IF NOT EXISTS student_marks_ext (
    usn STRING,
    name STRING,
    subject STRING,
    marks INT
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
TBLPROPERTIES ('skip.header.line.count'='1');

SELECT
    subject,
    COUNT(*) AS total_students,
    ROUND(AVG(marks), 2) AS avg_marks,
    MAX(marks) AS highest_marks,
    MIN(marks) AS lowest_marks,
    SUM(CASE WHEN marks >= 40 THEN 1 ELSE 0 END) AS passed_count
FROM student_marks_ext
GROUP BY subject
ORDER BY avg_marks DESC;
