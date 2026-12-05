import csv
import json
import os
import re
from collections import Counter

# Step 1 – Display file sizes
print("=== File sizes ===")
for filename in ["customers.csv", "reviews.txt", "transactions.json"]:
    print(f"{filename:<20} {os.path.getsize(filename)} bytes")

# Step 2 – Structured data: customers.csv
print("\n=== Structured: customers.csv (average age by membership) ===")

with open("customers.csv", "r", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

print("Records:", len(rows), "| Columns:", list(rows[0].keys()))

groups = {}
for r in rows:
    groups.setdefault(r["membership"], []).append(int(r["age"]))

for k in sorted(groups):
    print(f"{k:<6} | count={len(groups[k])} | avg_age={sum(groups[k]) / len(groups[k]):.1f}")

# Step 3 – Semi-structured data: transactions.json
print("\n=== Semi-structured: transactions.json ===")

with open("transactions.json", "r", encoding="utf-8") as file:
    tx = json.load(file)

ok = [t for t in tx if t["payment"]["status"] == "Success"]

print("Total transactions:", len(tx))
print("Successful transactions:", len(ok))
print("Revenue (successful):", sum(t["total"] for t in ok))

coupons = [t["transaction_id"] for t in tx if "coupon" in t]
print("Records with optional 'coupon' key:", coupons)

payment_modes = Counter(t["payment"]["mode"] for t in tx)
print("Payment modes:", dict(payment_modes))

# Step 4 – Unstructured data: reviews.txt
print("\n=== Unstructured: reviews.txt (keyword-based sentiment) ===")

with open("reviews.txt", "r", encoding="utf-8") as file:
    text = file.read()

pos = {
    "excellent", "great", "good", "comfortable", "helpful",
    "recommended", "durable", "strong", "happy", "worth"
}

neg = {"disappointed", "stopped", "cheap", "small", "not"}

for i, block in enumerate(text.split("\n\n"), start=1):
    if not block.strip():
        continue

    words = re.findall(r"[a-z]+", block.lower())
    p = sum(w in pos for w in words)
    n = sum(w in neg for w in words)

    print(f"Review {i}: pos={p} neg={n} -> {'Positive' if p >= n else 'Negative'}")
