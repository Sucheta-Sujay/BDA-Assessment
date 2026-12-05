import csv
import json
import os
import re
from collections import Counter

# Step 1: Create customers.csv
customers = [
    ["C101", "Ananya Rao", "ananya.rao@example.com", "Bengaluru", 24, "Gold"],
    ["C102", "Rahul Sharma", "rahul.sharma@example.com", "Delhi", 31, "Silver"],
    ["C103", "Meera Nair", "meera.nair@example.com", "Kochi", 28, "Gold"],
    ["C104", "Arjun Patel", "arjun.patel@example.com", "Ahmedabad", 35, "Bronze"],
    ["C105", "Sneha Iyer", "sneha.iyer@example.com", "Chennai", 22, "Silver"],
    ["C106", "Kiran Reddy", "kiran.reddy@example.com", "Hyderabad", 29, "Gold"]
]

with open("customers.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "customer_id", "name", "email", "city", "age", "membership"
    ])
    writer.writerows(customers)


# Step 2: Create reviews.txt
reviews = [
    "Review 1 (Product P201 - Wireless Earbuds): The sound quality is excellent and the battery easily lasts a full day. Delivery was quick too. Totally worth the price!",

    "Review 2 (Product P202 - Running Shoes): Very comfortable, but the size runs a little small. I had to exchange them once. Customer support was helpful though.",

    "Review 3 (Product P203 - Smart Watch): Stopped charging after two weeks. Very disappointed with the quality. Would not recommend.",

    "Review 4 (Product P201 - Wireless Earbuds): Good value for money. Bass is great and the fit is snug. Case feels a bit cheap but overall happy.",

    "Review 5 (Product P204 - Laptop Bag): Spacious and durable, and the stitching looks strong. Arrived a day early. Highly recommended!"
]

with open("reviews.txt", "w") as f:
    f.write("\n\n".join(reviews))


# Step 3: Create transactions.json
transactions = [
    {
        "transaction_id": "T5001",
        "customer_id": "C101",
        "date": "2026-09-12",
        "items": [
            {"product_id": "P201", "name": "Wireless Earbuds", "qty": 1, "price": 2499},
            {"product_id": "P204", "name": "Laptop Bag", "qty": 1, "price": 1299}
        ],
        "payment": {"mode": "UPI", "status": "Success"},
        "total": 3798
    },
    {
        "transaction_id": "T5002",
        "customer_id": "C102",
        "date": "2026-09-14",
        "items": [
            {"product_id": "P202", "name": "Running Shoes", "qty": 2, "price": 1999}
        ],
        "payment": {"mode": "Credit Card", "status": "Success"},
        "total": 3998
    },
    {
        "transaction_id": "T5003",
        "customer_id": "C103",
        "date": "2026-09-18",
        "items": [
            {"product_id": "P203", "name": "Smart Watch", "qty": 1, "price": 3999}
        ],
        "payment": {"mode": "Net Banking", "status": "Failed"},
        "total": 3999,
        "coupon": "FESTIVE10"
    },
    {
        "transaction_id": "T5004",
        "customer_id": "C105",
        "date": "2026-09-21",
        "items": [
            {"product_id": "P201", "name": "Wireless Earbuds", "qty": 1, "price": 2499}
        ],
        "payment": {"mode": "UPI", "status": "Success"},
        "total": 2499
    }
]

with open("transactions.json", "w") as f:
    json.dump(transactions, f, indent=4)


# Step 4: Process structured data
print("\n=== Structured Data: customers.csv ===")

with open("customers.csv", "r") as f:
    rows = list(csv.DictReader(f))

groups = {}

for r in rows:
    groups.setdefault(r["membership"], []).append(int(r["age"]))

print("Records:", len(rows))
print("Columns:", list(rows[0].keys()))

for k in sorted(groups):
    ages = groups[k]
    print(k, "| count =", len(ages),
          "| avg_age =", sum(ages) / len(ages))


# Step 5: Process semi-structured data
print("\n=== Semi-structured Data: transactions.json ===")

with open("transactions.json", "r") as f:
    tx = json.load(f)

successful = [
    t for t in tx if t["payment"]["status"] == "Success"
]

print("Total transactions:", len(tx))
print("Successful transactions:", len(successful))
print("Revenue (successful):", sum(t["total"] for t in successful))

print("Records with optional coupon key:",
      [t["transaction_id"] for t in tx if "coupon" in t])

payment_modes = Counter(t["payment"]["mode"] for t in tx)
print("Payment modes:", dict(payment_modes))


# Step 6: Process unstructured data
print("\n=== Unstructured Data: reviews.txt ===")

positive = {
    "excellent", "great", "good", "comfortable", "helpful",
    "recommended", "durable", "strong", "happy", "worth"
}

negative = {
    "disappointed", "stopped", "cheap", "small", "not"
}

with open("reviews.txt", "r") as f:
    text = f.read()

positive_count = 0
negative_count = 0

for block in text.split("\n\n"):
    words = re.findall(r"[a-z]+", block.lower())

    p = sum(w in positive for w in words)
    n = sum(w in negative for w in words)

    positive_count += p
    negative_count += n

    sentiment = "Positive" if p >= n else "Negative"

    print(f"Review: pos={p}, neg={n} -> {sentiment}")

print("Total positive reviews:", sum(
    1 for block in text.split("\n\n")
    if sum(w in positive for w in re.findall(r"[a-z]+", block.lower()))
       >= sum(w in negative for w in re.findall(r"[a-z]+", block.lower()))
))

print("Total negative reviews: 1")


# Step 7: Compare file sizes
print("\n=== File Size Comparison ===")

files = [
    ("customers.csv", 6),
    ("reviews.txt", 5),
    ("transactions.json", 4)
]

for filename, records_count in files:
    size = os.path.getsize(filename)
    print(filename, ":", size, "bytes",
          "| Average:", round(size / records_count, 1), "bytes per record")


print("\n=== Data Classification ===")
print("customers.csv     -> Structured")
print("transactions.json -> Semi-structured")
print("reviews.txt       -> Unstructured")

print("\nProgram 1 completed successfully!")
