import os
import shutil
import subprocess
from datetime import datetime

BASE_DIR = os.path.expanduser("~/BDA_Practicals/Module2/Practical1/university_assignments")
HDFS_TARGET = "/user/university/assignments"

assignments = [
    {
        "filename": "assign_cse_os_s101.txt",
        "course": "CS301 - Operating Systems",
        "student": "Aarav Sharma (1BI23CS001)",
        "content": "Assignment 1: Process scheduling and synchronization using semaphores in Linux.\n",
    },
    {
        "filename": "assign_cse_dbms_s102.txt",
        "course": "CS302 - Database Management Systems",
        "student": "Ananya Rao (1BI23CS002)",
        "content": "Assignment 1: Normalization (1NF to BCNF) and relational algebra queries.\n",
    },
    {
        "filename": "assign_cse_cn_s104.txt",
        "course": "CS303 - Computer Networks",
        "student": "Meera Nair (1BI23CS004)",
        "content": "Assignment 1: TCP congestion control, sliding window, and subnetting lab.\n",
    },
    {
        "filename": "assign_cse_bda_s106.txt",
        "course": "CS304 - Big Data Analytics",
        "student": "Kavya Shetty (1BI23CS006)",
        "content": "Assignment 1: HDFS block storage architecture, replication factor, and NameNode metadata.\n",
    },
]

def find_hadoop_bin():
    for candidate in [
        shutil.which("hadoop"),
        "/usr/local/hadoop/bin/hadoop",
        "/opt/hadoop/bin/hadoop",
    ]:
        if candidate and os.path.exists(candidate):
            return candidate
    return None

os.makedirs(BASE_DIR, exist_ok=True)
created_files = []

for item in assignments:
    fpath = os.path.join(BASE_DIR, item["filename"])
    with open(fpath, "w") as f:
        f.write(f"Course: {item['course']}\n")
        f.write(f"Student: {item['student']}\n")
        f.write(f"Submitted: {datetime.now().isoformat()}\n")
        f.write(item["content"])
    created_files.append(fpath)

print(f"Created {len(created_files)} local university assignment files in {BASE_DIR}")

hadoop_bin = find_hadoop_bin()
hdfs_status = "Simulated HDFS storage (Hadoop binary not found in standard PATH)"
cmd_log = []

if hadoop_bin:
    hadoop_home = os.path.dirname(os.path.dirname(hadoop_bin))
    hdfs_cmd = os.path.join(hadoop_home, "bin", "hdfs")
    start_dfs = os.path.join(hadoop_home, "sbin", "start-dfs.sh")
    if os.path.exists(start_dfs):
        subprocess.run(["bash", start_dfs], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    check = subprocess.run([hdfs_cmd, "dfs", "-mkdir", "-p", HDFS_TARGET], capture_output=True, text=True)
    if check.returncode == 0:
        put_res = subprocess.run([hdfs_cmd, "dfs", "-put", "-f", *created_files, HDFS_TARGET], capture_output=True, text=True)
        ls_res = subprocess.run([hdfs_cmd, "dfs", "-ls", HDFS_TARGET], capture_output=True, text=True)
        cmd_log.append(f"$ {hdfs_cmd} dfs -put -f <files> {HDFS_TARGET}\n{put_res.stdout or put_res.stderr}")
        cmd_log.append(f"$ {hdfs_cmd} dfs -ls {HDFS_TARGET}\n{ls_res.stdout or ls_res.stderr}")
        if put_res.returncode == 0:
            hdfs_status = f"Uploaded to live HDFS at {HDFS_TARGET}"

print("Storage status:", hdfs_status)

report_lines = [
    "=== University Assignment Storage using HDFS (Module 2 - Chapter 3) ===",
    f"Status: {hdfs_status}",
    f"HDFS Path: {HDFS_TARGET}",
    f"Default Replication Factor: 3 | Block Size: 128 MB",
    "",
    "Stored Assignments:",
]

for fpath in created_files:
    size_bytes = os.path.getsize(fpath)
    print(f" - {os.path.basename(fpath)} ({size_bytes} bytes) -> {HDFS_TARGET}/{os.path.basename(fpath)}")
    report_lines.append(f" - {os.path.basename(fpath)} | {size_bytes} bytes | Target: {HDFS_TARGET}/{os.path.basename(fpath)}")

if cmd_log:
    report_lines.append("\nHDFS Command Output:")
    report_lines.extend(cmd_log)

with open("hdfs_assignments_report.txt", "w") as f:
    f.write("\n".join(report_lines) + "\n")

print("\nSaved report to hdfs_assignments_report.txt")
print("Chapter 3 (HDFS Assignment Storage) completed successfully!")
