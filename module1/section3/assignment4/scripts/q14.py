# Name: Sourav | Question 14 - Sending the daily report to the accountant

import json
import os.path
import sys


def to_json(report):
    """Serialize a report dictionary to a pretty-printed JSON string with sorted keys."""
    return json.dumps(report, indent=2, sort_keys=True)


def from_json(text):
    """Parse a JSON string back into a Python dictionary."""
    return json.loads(text)


def report_filename(branch, date, folder="reports"):
    """Build a platform-safe JSON report file path from folder, branch, and date."""
    slug = "_".join(branch.lower().split())
    return os.path.join(folder, f"{slug}_{date}.json")


DAILY = {
    "branch": "Hauz Khas",
    "date": "2026-07-27",
    "orders": 20,
    "revenue": 8460,
    "top_items": ["dal tadka", "roti", "paneer butter masala"],
    "ratings": {"mean": 4.1, "median": 4.0},
}

json_text = to_json(DAILY)
print(json_text)

restored = from_json(json_text)
print(f"\nSame data after the round trip? {restored == DAILY}")
print(f"Revenue read back    : {restored['revenue']}  {type(restored['revenue']).__name__}")
print(f"Top item read back   : {restored['top_items'][0]}")

path = report_filename(DAILY["branch"], DAILY["date"])
print(f"\nFile path       : {path}")
print(f"Folder          : {os.path.dirname(path)}")
print(f"File name       : {os.path.basename(path)}")
print(f"Extension       : {os.path.splitext(path)[1]}")
print(f"Already on disk? {os.path.exists(path)}")

ver = sys.version_info
print(f"\nRunning on Python {ver.major}.{ver.minor}.{ver.micro}")
print(f"Script name: {os.path.basename(sys.argv[0])}")
