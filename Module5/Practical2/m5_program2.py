import csv
import json
from datetime import datetime

CSV_FILE = "fraud_alerts.csv"
REPORT_FILE = "fraud_detection_report.txt"

stream_txns = [
    {"txn_id": "TXN-901", "customer_id": "C1", "amount": 90000.0, "city": "Bengaluru", "spread_km": 16553.16, "velocity_per_hr": 8},
    {"txn_id": "TXN-902", "customer_id": "C2", "amount": 800.0, "city": "New York", "spread_km": 17134.62, "velocity_per_hr": 7},
    {"txn_id": "TXN-903", "customer_id": "C3", "amount": 75000.0, "city": "Davangere", "spread_km": 0.0, "velocity_per_hr": 1},
    {"txn_id": "TXN-904", "customer_id": "C1", "amount": 115000.0, "city": "London", "spread_km": 16553.16, "velocity_per_hr": 9},
    {"txn_id": "TXN-905", "customer_id": "C4", "amount": 2400.0, "city": "Harihar", "spread_km": 12.5, "velocity_per_hr": 2},
]

alerts = []
evaluations = []

for tx in stream_txns:
    reasons = []
    score = 0
    if tx["amount"] >= 85000:
        reasons.append("HIGH_AMOUNT")
        score += 40
    if tx["spread_km"] >= 5000:
        reasons.append("GEO_SPREAD_ANOMALY")
        score += 40
    if tx["velocity_per_hr"] >= 5:
        reasons.append("HIGH_VELOCITY")
        score += 20

    status = "FRAUD_DETECTED" if score >= 60 else "SAFE"
    record = {**tx, "risk_score": score, "status": status, "reasons": "|".join(reasons) if reasons else "NORMAL"}
    evaluations.append(record)
    if status == "FRAUD_DETECTED":
        alerts.append(record)

with open(CSV_FILE, "w", newline="") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["txn_id", "customer_id", "amount", "city", "spread_km", "velocity_per_hr", "risk_score", "status", "reasons"],
    )
    writer.writeheader()
    writer.writerows(alerts)

print("=== Real-Time Fraud Detection on Streaming Data (Module 5 - Chapter 15) ===")
for ev in evaluations:
    print(
        f"  {ev['txn_id']} | {ev['customer_id']} | Rs. {ev['amount']:>9.2f} | "
        f"Spread: {ev['spread_km']:>8.2f} km | Score: {ev['risk_score']:>3} | {ev['status']} ({ev['reasons']})"
    )

print(f"\nTotal fraud transactions: {len(alerts)}")
print(f"Fraud alert file created: {CSV_FILE}")

with open(REPORT_FILE, "w") as f:
    f.write("Real-Time Fraud Detection Report (Module 5 - Chapter 15)\n")
    f.write(f"Generated: {datetime.now().isoformat()}\n")
    f.write(f"Total transactions evaluated: {len(evaluations)} | Fraud alerts: {len(alerts)}\n\n")
    f.write(json.dumps(evaluations, indent=2) + "\n")

print(f"Saved report to {REPORT_FILE}")
print("Chapter 15 (Real-Time Fraud Detection) completed successfully!")
