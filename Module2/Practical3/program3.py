import csv
import os
from collections import Counter

# Create sample CDR dataset
os.makedirs("telecom/cdr/2026/10", exist_ok=True)

filename = "telecom/cdr/2026/10/cdr_20261001.csv"

records = [
    ["C0001", "9845012345", "9886011122", "TWR101", "SUCCESS"],
    ["C0002", "9845098765", "9900112233", "TWR102", "DROPPED"],
    ["C0003", "9731045678", "9845012345", "TWR101", "DROPPED"],
    ["C0004", "9886011122", "9740055566", "TWR205", "SUCCESS"],
    ["C0005", "9900112233", "9731045678", "TWR310", "DROPPED"],
    ["C0006", "9740055566", "9845098765", "TWR102", "SUCCESS"],
    ["C0007", "9845012345", "9740055566", "TWR101", "FAILED"],
    ["C0008", "9731045678", "9900112233", "TWR310", "DROPPED"],
    ["C0009", "9886011122", "9845012345", "TWR101", "DROPPED"],
    ["C0010", "9845098765", "9731045678", "TWR205", "SUCCESS"],
    ["C0011", "9900112233", "9886011122", "TWR102", "DROPPED"],
    ["C0012", "9740055566", "9731045678", "TWR310", "SUCCESS"],
    ["C0013", "9845012345", "9900112233", "TWR101", "DROPPED"],
    ["C0014", "9731045678", "9845098765", "TWR411", "SUCCESS"],
    ["C0015", "9886011122", "9740055566", "TWR310", "DROPPED"],
    ["C0016", "9845098765", "9886011122", "TWR102", "FAILED"]
]

# Store CDR records
with open(filename, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "call_id", "caller", "callee", "tower_id", "call_status"
    ])
    writer.writerows(records)

print("CDR data stored successfully.")

# Mapper: select DROPPED calls
mapped = []

with open(filename, "r") as f:
    reader = csv.DictReader(f)

    for row in reader:
        if row["call_status"] == "DROPPED":
            mapped.append((row["tower_id"], 1))

# Combiner and Reducer
counts = Counter()

for tower, value in mapped:
    counts[tower] += value

# Display output
print("\nDropped calls per tower:")

for tower, count in sorted(counts.items()):
    print(tower, count)

# Store results
os.makedirs("telecom/output", exist_ok=True)

with open("telecom/output/results.txt", "w") as f:
    for tower, count in sorted(counts.items()):
        f.write(f"{tower} {count}\n")

print("\nResults saved in telecom/output/results.txt")
