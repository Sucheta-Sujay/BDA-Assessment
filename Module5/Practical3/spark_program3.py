import csv
import math
from datetime import datetime
from collections import defaultdict

# Customer risk profiles
risk_profiles = {
    "C1": 50000,
    "C2": 20000,
    "C3": 60000
}

# Sample transaction data
transactions = [
    ["T1", "C1", 2000, "Mysuru", 12.2958, 76.6394, "2026-11-01 10:00:10"],
    ["T2", "C1", 3000, "Mumbai", 19.0760, 72.8777, "2026-11-01 10:02:00"],
    ["T3", "C1", 90000, "Delhi", 28.6139, 77.2090, "2026-11-01 10:03:30"],
    ["T4", "C2", 450, "Bengaluru", 12.9716, 77.5946, "2026-11-01 10:00:40"],
    ["T5", "C2", 800, "Bengaluru", 12.9352, 77.6245, "2026-11-01 10:01:50"],
    ["T6", "C2", 300, "Bengaluru", 12.9698, 77.7500, "2026-11-01 10:03:00"],
    ["T7", "C3", 75000, "Chennai", 13.0827, 80.2707, "2026-11-01 10:02:15"]
]

# Convert transaction timestamps into datetime objects
for transaction in transactions:
    transaction.append(
        datetime.strptime(transaction[6], "%Y-%m-%d %H:%M:%S")
    )


# Calculate distance between two geographical locations
def haversine(lat1, lon1, lat2, lon2):
    radius = 6371  # Earth's radius in kilometres

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        + math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radius * c


# Group transactions by customer
customer_transactions = defaultdict(list)

for transaction in transactions:
    customer_id = transaction[1]
    customer_transactions[customer_id].append(transaction)


fraud_alerts = []

print("\n========== FRAUD DETECTION SYSTEM ==========")

# Analyse each customer's transactions
for customer_id, records in customer_transactions.items():

    records.sort(key=lambda x: x[7])

    # Use the first transaction as the beginning of the
    # five-minute analysis window for this sample dataset.
    start_time = records[0][7]

    window_records = [
        record for record in records
        if (record[7] - start_time).total_seconds() <= 300
    ]

    max_amount = max(record[2] for record in window_records)

    # Calculate the maximum pairwise geographical distance
    max_distance = 0

    for i in range(len(window_records)):
        for j in range(i + 1, len(window_records)):
            distance = haversine(
                window_records[i][4],
                window_records[i][5],
                window_records[j][4],
                window_records[j][5]
            )

            max_distance = max(max_distance, distance)

    # Risk scoring
    risk_score = 0

    if len(window_records) >= 3 and max_distance > 500:
        risk_score += 60

    if max_amount > risk_profiles[customer_id]:
        risk_score += 40

    print(f"\nCustomer ID: {customer_id}")
    print(f"Number of transactions: {len(window_records)}")
    print(f"Maximum transaction amount: Rs. {max_amount}")
    print(f"Geographical spread: {max_distance:.2f} km")
    print(f"Risk score: {risk_score}")

    # Flag transactions if risk score is 60 or above
    if risk_score >= 60:
        print("STATUS: FRAUD DETECTED")

        for record in window_records:
            fraud_alerts.append([
                record[0],
                customer_id,
                record[2],
                record[3],
                risk_score,
                "FRAUD"
            ])
    else:
        print("STATUS: SAFE")


# Save fraud alerts to CSV
with open("fraud_alerts.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Transaction_ID",
        "Customer_ID",
        "Amount",
        "Location",
        "Risk_Score",
        "Status"
    ])

    writer.writerows(fraud_alerts)


print("\n========== FRAUD ALERT SUMMARY ==========")
print("Total fraud transactions:", len(fraud_alerts))
print("Fraud alert file created: fraud_alerts.csv")
