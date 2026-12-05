import re
import csv
import hashlib

INPUT_FILE = "access.log"
OUTPUT_FILE = "clickstream_clean.csv"

# Sample web server access logs
sample_logs = [
    '192.168.1.10 - - [01/Nov/2026:10:00:00 +0530] "GET /home HTTP/1.1" 200 1024 "-" "Mozilla/5.0"',
    '192.168.1.11 - - [01/Nov/2026:10:05:00 +0530] "POST /login HTTP/1.1" 200 2048 "-" "Chrome/120"',
    '192.168.1.12 - - [01/Nov/2026:10:10:00 +0530] "GET /account HTTP/1.1" 404 512 "-" "Mozilla/5.0"',
    '192.168.1.13 - - [01/Nov/2026:10:15:00 +0530] "GET /transfer HTTP/1.1" 200 4096 "-" "Googlebot"',
    '192.168.1.14 - - [01/Nov/2026:10:20:00 +0530] "GET /balance HTTP/1.1" 500 256 "-" "Chrome/120"'
]

# Create access log file
with open(INPUT_FILE, "w") as f:
    for log in sample_logs:
        f.write(log + "\n")

print("Access log file created successfully.")

# Regular expression to extract log fields
pattern = re.compile(
    r'^(\S+) \S+ \S+ \[([^\]]+)\] '
    r'"([A-Z]+) ([^ ]+) [^"]+" '
    r'(\d{3}) \S+ "[^"]*" "([^"]*)"'
)

# Extract and parse log records
parsed_logs = []

with open(INPUT_FILE, "r") as f:
    for line in f:
        match = pattern.match(line.strip())

        if match:
            parsed_logs.append({
                "ip_address": match.group(1),
                "timestamp": match.group(2),
                "http_method": match.group(3),
                "request_url": match.group(4),
                "status_code": int(match.group(5)),
                "user_agent": match.group(6)
            })

print("\n=== Parsed Log Records ===")
for record in parsed_logs:
    print(record)

# Validate records and filter successful responses
valid_logs = [
    record for record in parsed_logs
    if record["ip_address"]
    and record["timestamp"]
    and record["request_url"].startswith("/")
]

successful_logs = [
    record for record in valid_logs
    if 200 <= record["status_code"] < 400
]

# Remove bots, crawlers and spiders
clean_logs = [
    record for record in successful_logs
    if not re.search(
        r"(bot|crawler|spider)",
        record["user_agent"],
        re.IGNORECASE
    )
]

print("\n=== Cleaned Records ===")
for record in clean_logs:
    print(record)

# Hash IP addresses using SHA-256
final_data = []

for record in clean_logs:
    hashed_ip = hashlib.sha256(
        record["ip_address"].encode("utf-8")
    ).hexdigest()

    final_data.append({
        "masked_ip": hashed_ip,
        "timestamp": record["timestamp"],
        "http_method": record["http_method"],
        "request_url": record["request_url"],
        "status_code": record["status_code"],
        "user_agent": record["user_agent"]
    })

# Store final transformed records
with open(OUTPUT_FILE, "w", newline="") as f:
    fieldnames = [
        "masked_ip",
        "timestamp",
        "http_method",
        "request_url",
        "status_code",
        "user_agent"
    ]

    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(final_data)

print("\n=== Final ETL Output ===")
for record in final_data:
    print(record)

print("\nTotal input records:", len(sample_logs))
print("Total parsed records:", len(parsed_logs))
print("Total successful and valid records:", len(successful_logs))
print("Total cleaned records:", len(clean_logs))

print("\nCleaned data saved to:", OUTPUT_FILE)
print("\nProgram 3 completed successfully!")
