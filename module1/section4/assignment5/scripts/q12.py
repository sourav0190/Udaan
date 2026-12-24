# Name: Sourav | Question 12 - Keeping a permanent shift log

import csv
import json
import os

FOLDER = "plant_data"
LOG_FILE = os.path.join(FOLDER, "shift_log.txt")
CSV_FILE = os.path.join(FOLDER, "readings.csv")
JSON_FILE = os.path.join(FOLDER, "summary.json")

READINGS = [
    ("09:15", "CNC-01", 68.4, "OK"),
    ("09:20", "CNC-02", 71.2, "OK"),
    ("09:25", "PRESS-01", 55.1, "OK"),
    ("09:30", "CNC-01", 91.5, "CRITICAL"),
    ("09:35", "CNC-02", 76.8, "HIGH"),
]

os.makedirs(FOLDER, exist_ok=True)

# "w" mode creates a new file or erases and overwrites any existing file with the same name.
with open(LOG_FILE, "w", encoding="utf-8") as f:
    f.write("SHIFT LOG 2026-07-27 morning\n")
    for time_str, machine, temp, status in READINGS:
        f.write(f"{time_str} {machine:<10} {temp:>5.1f} {status}\n")

with open(LOG_FILE, "a", encoding="utf-8") as f:
    f.write("09:40 CNC-01 tripped, operator informed\n")

print("--- shift_log.txt ---")
with open(LOG_FILE, "r", encoding="utf-8") as f:
    print(f.read(), end="")

print("--- only the CRITICAL and HIGH lines ---")
with open(LOG_FILE, "r", encoding="utf-8") as f:
    for line_no, line in enumerate(f, start=1):
        if "CRITICAL" in line or "HIGH" in line:
            print(f"{line_no}: {line.rstrip()}")

# newline="" lets the csv module handle line endings itself and prevents extra blank lines on Windows.
with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["time", "machine", "temp", "status"])
    writer.writerows(READINGS)

print("\nRows above 70 C read back from the CSV:")
with open(CSV_FILE, "r", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if float(row["temp"]) > 70:
            print(f"  {row['time']} {row['machine']} {row['temp']} {row['status']}")

summary = {
    "date": "2026-07-27",
    "shift": "morning",
    "readings": len(READINGS),
    "critical": sum(1 for r in READINGS if r[3] == "CRITICAL"),
    "machines": sorted({r[1] for r in READINGS}),
}

with open(JSON_FILE, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)

with open(JSON_FILE, "r", encoding="utf-8") as f:
    loaded_summary = json.load(f)
print(f"\nSummary read back from JSON: {loaded_summary}")

print(f"\nFiles now in {FOLDER}")
for fname in sorted(os.listdir(FOLDER)):
    size = os.path.getsize(os.path.join(FOLDER, fname))
    print(f"  {fname:<16}{size:>5} bytes")

yesterday_path = os.path.join(FOLDER, "shift_log_yesterday.txt")
print(f"\nDoes yesterday's log exist? {os.path.exists(yesterday_path)}")
