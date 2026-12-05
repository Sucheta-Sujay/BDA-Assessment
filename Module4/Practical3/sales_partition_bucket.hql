CREATE DATABASE IF NOT EXISTS retail_hive;
USE retail_hive;

SET hive.exec.dynamic.partition=true;
SET hive.exec.dynamic.partition.mode=nonstrict;
SET hive.enforce.bucketing=true;

CREATE TABLE IF NOT EXISTS sales_staging (
    txn_id STRING,
    customer_id INT,
    region STRING,
    category STRING,
    amount DOUBLE,
    txn_date STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
TBLPROPERTIES ('skip.header.line.count'='1');

CREATE TABLE IF NOT EXISTS sales_partitioned_bucketed (
    txn_id STRING,
    customer_id INT,
    category STRING,
    amount DOUBLE,
    txn_date STRING
)
PARTITIONED BY (region STRING)
CLUSTERED BY (customer_id) INTO 4 BUCKETS
STORED AS ORC;

INSERT OVERWRITE TABLE sales_partitioned_bucketed PARTITION (region)
SELECT txn_id, customer_id, category, amount, txn_date, region
FROM sales_staging;

SELECT
    region,
    category,
    COUNT(*) AS txn_count,
    ROUND(SUM(amount), 2) AS total_revenue,
    ROUND(AVG(amount), 2) AS avg_order_value
FROM sales_partitioned_bucketed
GROUP BY region, category
ORDER BY total_revenue DESC;
