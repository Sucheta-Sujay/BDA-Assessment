import subprocess
import time
import json
from pymongo import MongoClient

students = [
    {"student_id": 101, "name": "Aarav Sharma", "dept": "CSE", "cgpa": 8.6, "city": "Davangere"},
    {"student_id": 102, "name": "Ananya Rao", "dept": "ECE", "cgpa": 9.1, "city": "Bengaluru"},
    {"student_id": 103, "name": "Rohan Kulkarni", "dept": "ISE", "cgpa": 8.2, "city": "Hubballi"},
    {"student_id": 104, "name": "Meera Nair", "dept": "CSE", "cgpa": 9.4, "city": "Mysuru"},
    {"student_id": 105, "name": "Vikram Gowda", "dept": "EEE", "cgpa": 7.9, "city": "Harihar"},
    {"student_id": 106, "name": "Kavya Shetty", "dept": "CSE", "cgpa": 8.9, "city": "Shivamogga"},
]

def ensure_services():
    subprocess.run(["sudo", "service", "mysql", "start"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["sudo", "service", "mongod", "start"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)

def run_mysql():
    sql_statements = [
        "CREATE DATABASE IF NOT EXISTS college_migration;",
        "USE college_migration;",
        "DROP TABLE IF EXISTS students;",
        """CREATE TABLE students (
            student_id INT PRIMARY KEY,
            name VARCHAR(100),
            dept VARCHAR(20),
            cgpa DECIMAL(3,1),
            city VARCHAR(50)
        );""",
    ]
    for s in students:
        sql_statements.append(
            f"INSERT INTO students VALUES ({s['student_id']}, '{s['name']}', '{s['dept']}', {s['cgpa']}, '{s['city']}');"
        )
    sql_statements.append("SELECT COUNT(*) AS mysql_count FROM students;")
    sql_statements.append("SELECT * FROM students ORDER BY student_id;")

    full_sql = "\n".join(sql_statements)
    res = subprocess.run(["mysql", "-u", "root"], input=full_sql, text=True, capture_output=True)
    if res.returncode != 0:
        res = subprocess.run(["sudo", "mysql"], input=full_sql, text=True, capture_output=True)
    return res.stdout, res.stderr

def run_mongodb():
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
    db = client["college_migration"]
    col = db["students"]
    col.delete_many({})
    start_t = time.perf_counter()
    col.insert_many([dict(s) for s in students])
    elapsed_ms = (time.perf_counter() - start_t) * 1000
    docs = list(col.find({}, {"_id": 0}).sort("student_id", 1))
    client.close()
    return docs, elapsed_ms

ensure_services()

print("=== 1. MySQL Relational Storage ===")
mysql_out, mysql_err = run_mysql()
if mysql_err:
    print("MySQL info/err:", mysql_err.strip())
print(mysql_out.strip())

print("\n=== 2. MongoDB Document Migration ===")
try:
    mongo_docs, mongo_ms = run_mongodb()
    print(f"Inserted {len(mongo_docs)} documents into college_migration.students in {mongo_ms:.2f} ms")
    print(json.dumps(mongo_docs, indent=2))
except Exception as e:
    mongo_docs, mongo_ms = [], 0.0
    print("MongoDB note:", e)

with open("migration_summary.txt", "w") as f:
    f.write("College Student Database Migration (MySQL -> MongoDB)\n")
    f.write(f"Total records migrated: {len(students)}\n")
    f.write(f"MongoDB insert time: {mongo_ms:.2f} ms\n\n")
    f.write("--- MySQL Output ---\n")
    f.write(mysql_out + "\n")
    f.write("--- MongoDB Documents ---\n")
    f.write(json.dumps(mongo_docs, indent=2) + "\n")

print("\nSaved summary to migration_summary.txt")
print("Program 2 completed successfully!")
