import subprocess
import time
import json
from pymongo import MongoClient

subprocess.run(["sudo", "service", "mongod", "start"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)

client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=5000)
db = client["college_db"]
students_col = db["Student"]

students_col.delete_many({})

records = [
    {"roll_no": "CS01", "name": "Aarav Sharma", "dept": "CSE", "sem": 6, "marks": 88, "attendance": 92.0},
    {"roll_no": "CS02", "name": "Ananya Rao", "dept": "CSE", "sem": 6, "marks": 94, "attendance": 96.5},
    {"roll_no": "CS03", "name": "Rohan Kulkarni", "dept": "CSE", "sem": 6, "marks": 76, "attendance": 81.0},
    {"roll_no": "EC01", "name": "Meera Nair", "dept": "ECE", "sem": 6, "marks": 91, "attendance": 94.0},
    {"roll_no": "EC02", "name": "Vikram Gowda", "dept": "ECE", "sem": 6, "marks": 68, "attendance": 77.5},
    {"roll_no": "IS01", "name": "Kavya Shetty", "dept": "ISE", "sem": 6, "marks": 85, "attendance": 89.0},
]

students_col.insert_many(records)

dept_stats = list(students_col.aggregate([
    {
        "$group": {
            "_id": "$dept",
            "student_count": {"$sum": 1},
            "avg_marks": {"$avg": "$marks"},
            "max_marks": {"$max": "$marks"},
            "avg_attendance": {"$avg": "$attendance"},
        }
    },
    {"$sort": {"avg_marks": -1}},
]))

for d in dept_stats:
    d["avg_marks"] = round(d["avg_marks"], 2)
    d["avg_attendance"] = round(d["avg_attendance"], 2)

top_students = list(students_col.find(
    {"marks": {"$gte": 85}},
    {"_id": 0}
).sort("marks", -1))

print("=== Student Performance Analysis (college_db.Student) ===")
print("\nDepartment-wise Performance:")
print(json.dumps(dept_stats, indent=2))

print("\nHigh Performers (Marks >= 85):")
print(json.dumps(top_students, indent=2))

with open("student_performance_report.txt", "w") as f:
    f.write("Student Performance Analysis Report (college_db.Student)\n")
    f.write(f"Total students analyzed: {len(records)}\n\n")
    f.write("Department Summary:\n" + json.dumps(dept_stats, indent=2) + "\n\n")
    f.write("High Performers:\n" + json.dumps(top_students, indent=2) + "\n")

client.close()
print("\nSaved report to student_performance_report.txt")
print("Chapter 7 (Student Performance Analysis) completed successfully!")
