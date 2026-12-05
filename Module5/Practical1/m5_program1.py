import json
from collections import defaultdict
from datetime import datetime

REPORT_FILE = "stream_processing_report.txt"

stream_batches = [
    [
        {"event_id": "E-1001", "topic": "payments", "window": "W1 (14:00-14:05)", "amount": 1250.0, "latency_ms": 42, "status": "OK"},
        {"event_id": "E-1002", "topic": "payments", "window": "W1 (14:00-14:05)", "amount": 8450.0, "latency_ms": 58, "status": "OK"},
        {"event_id": "E-1003", "topic": "payments", "window": "W1 (14:00-14:05)", "amount": 95000.0, "latency_ms": 310, "status": "HIGH_VALUE_ALERT"},
    ],
    [
        {"event_id": "E-1004", "topic": "payments", "window": "W2 (14:05-14:10)", "amount": 2100.0, "latency_ms": 39, "status": "OK"},
        {"event_id": "E-1005", "topic": "payments", "window": "W2 (14:05-14:10)", "amount": 3400.0, "latency_ms": 47, "status": "OK"},
        {"event_id": "E-1006", "topic": "payments", "window": "W2 (14:05-14:10)", "amount": 128000.0, "latency_ms": 425, "status": "HIGH_VALUE_ALERT"},
    ],
]

window_stats = defaultdict(lambda: {"events": 0, "total_amount": 0.0, "total_latency": 0, "alerts": 0})
alerts = []

for batch_idx, batch in enumerate(stream_batches, start=1):
    for ev in batch:
        w = ev["window"]
        st = window_stats[w]
        st["events"] += 1
        st["total_amount"] += ev["amount"]
        st["total_latency"] += ev["latency_ms"]
        if ev["amount"] >= 50000 or ev["status"] != "OK":
            st["alerts"] += 1
            alerts.append({**ev, "batch": batch_idx})

summary = []
for win, st in window_stats.items():
    summary.append({
        "window": win,
        "events": st["events"],
        "total_amount": round(st["total_amount"], 2),
        "avg_latency_ms": round(st["total_latency"] / st["events"], 2),
        "alerts": st["alerts"],
    })

print("=== Real-Time Streaming Data Processing (Module 5 - Chapter 14) ===")
print("\nWindow Aggregations:")
print(json.dumps(summary, indent=2))

print("\nStreaming Alerts:")
print(json.dumps(alerts, indent=2))

with open(REPORT_FILE, "w") as f:
    f.write("Real-Time Streaming Data Processing Report (Module 5 - Chapter 14)\n")
    f.write(f"Generated: {datetime.now().isoformat()}\n")
    f.write(f"Batches Processed: {len(stream_batches)} | Total Alerts: {len(alerts)}\n\n")
    f.write("Window Aggregations:\n" + json.dumps(summary, indent=2) + "\n\n")
    f.write("Streaming Alerts:\n" + json.dumps(alerts, indent=2) + "\n")

print(f"\nSaved report to {REPORT_FILE}")
print("Chapter 14 (Real-Time Streaming Processing) completed successfully!")
