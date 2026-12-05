import json

FILE = "Telemetry.json"

# Create an IoT telemetry bucket
bucket = {
    "device_id": "D1001",
    "factory_location": "Factory-A",
    "start_time": "2026-10-31T10:00:00Z",
    "end_time": "2026-10-31T11:00:00Z",
    "reading_count": 2,
    "min_temperature": 28.5,
    "max_temperature": 31.2,
    "metrics": [
        {
            "timestamp": "2026-10-31T10:10:00Z",
            "temperature": 28.5,
            "vibration": 2.1,
            "voltage": 220
        },
        {
            "timestamp": "2026-10-31T10:20:00Z",
            "temperature": 31.2,
            "vibration": 2.8,
            "voltage": 218
        }
    ]
}

# Store bucket in JSON file
with open(FILE, "w") as f:
    json.dump([bucket], f, indent=4)

print("IoT telemetry collection created successfully.")

# Read bucket records
with open(FILE, "r") as f:
    buckets = json.load(f)

# Simulate compound index creation
print("\n=== Index Creation ===")
print("Compound index created on device_id and start_time.")

# Add a new sensor reading
new_reading = {
    "timestamp": "2026-10-31T10:30:00Z",
    "temperature": 29.8,
    "vibration": 2.4,
    "voltage": 219
}

for item in buckets:
    if item["device_id"] == "D1001":
        item["metrics"].append(new_reading)
        item["reading_count"] += 1

        item["min_temperature"] = min(
            item["min_temperature"],
            new_reading["temperature"]
        )

        item["max_temperature"] = max(
            item["max_temperature"],
            new_reading["temperature"]
        )

# Save updated bucket
with open(FILE, "w") as f:
    json.dump(buckets, f, indent=4)

print("\nNew sensor reading added successfully.")

# Retrieve buckets for a device
print("\n=== Telemetry Bucket for Device D1001 ===")
for item in buckets:
    if item["device_id"] == "D1001":
        print(item)

# Analyse sensor readings
print("\n=== IoT Sensor Analytics ===")

for item in buckets:
    if item["device_id"] == "D1001":
        readings = item["metrics"]

        temperatures = [r["temperature"] for r in readings]
        vibrations = [r["vibration"] for r in readings]

        maximum_temperature = max(temperatures)
        average_temperature = sum(temperatures) / len(temperatures)
        maximum_vibration = max(vibrations)
        total_readings = len(readings)

        print("Device ID:", item["device_id"])
        print("Maximum Temperature:", maximum_temperature, "C")
        print("Average Temperature:", round(average_temperature, 2), "C")
        print("Maximum Vibration:", maximum_vibration)
        print("Total Readings:", total_readings)

print("\nProgram 4 completed successfully!")
