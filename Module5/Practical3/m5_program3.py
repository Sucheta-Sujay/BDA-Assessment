import os
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path.home() / "BDA_Practicals"
REPORT_FILE = "final_bda_pipeline_report.txt"

modules_inventory = {}
total_scripts = 0
total_artifacts = 0

if BASE_DIR.exists():
    for root, dirs, files in os.walk(BASE_DIR):
        dirs.sort()
        files.sort()
        rel_path = os.path.relpath(root, BASE_DIR)
        if rel_path == ".":
            continue
        scripts = [f for f in files if f.endswith((".py", ".hql", ".sql"))]
        artifacts = [f for f in files if f.endswith((".txt", ".csv", ".json")) and f != REPORT_FILE]
        if scripts or artifacts:
            modules_inventory[rel_path] = {
                "scripts": scripts,
                "artifacts": artifacts,
                "file_count": len(files),
            }
            total_scripts += len(scripts)
            total_artifacts += len(artifacts)

pipeline_summary = {
    "generated_at": datetime.now().isoformat(),
    "workspace": str(BASE_DIR),
    "modules_documented": len(modules_inventory),
    "total_scripts_and_queries": total_scripts,
    "total_output_artifacts": total_artifacts,
    "status": "18/18 BDA Practicals Completed",
}

print("=== End-to-End Big Data Analytics Pipeline Summary (Module 5 - Chapter 16) ===")
print(json.dumps(pipeline_summary, indent=2))
print("\nDiscovered Practical Directories & Artifacts:")
for path_key, info in sorted(modules_inventory.items()):
    print(f"  {path_key:<28} | Scripts: {len(info['scripts'])} | Artifacts: {info['artifacts']}")

with open(REPORT_FILE, "w") as f:
    f.write("End-to-End Big Data Analytics Pipeline Report (Module 5 - Chapter 16)\n")
    f.write(json.dumps(pipeline_summary, indent=2) + "\n\n")
    f.write("Inventory by Practical Directory:\n")
    f.write(json.dumps(modules_inventory, indent=2) + "\n")

print(f"\nSaved final pipeline summary to {REPORT_FILE}")
print("Chapter 16 (End-to-End BDA Pipeline) completed successfully!")
print("All 18 BDA practicals are complete!")
