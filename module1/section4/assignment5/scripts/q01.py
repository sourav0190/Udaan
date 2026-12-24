# Name: Prachi | Question 1 - The machine ID card

import platform
import sys

# Constants are written in capitals so nobody changes them by mistake.
PLANT_NAME = "Shakti Gears Pvt. Ltd."
LOCATION = "Okhla Phase 2, New Delhi"
SAFE_TEMP_C = 75.0

# Everything the sensor sends arrives as text, even the numbers.
raw = {
    "machine_id": "CNC-01",
    "temperature": "68.4",
    "spindle_rpm": "2400",
    "parts_made": "312",
    "is_running": "1",
}

version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
print("PlantPulse setup check")
print(f"  Python version : {version}")
print(f"  Running on     : {platform.system()}\n")

# Convert raw text values into numeric and boolean types (bool("0") is True, so convert via int first)
temperature = float(raw["temperature"])
spindle_rpm = int(raw["spindle_rpm"])
parts_made = int(raw["parts_made"])
is_running = bool(int(raw["is_running"]))

print(f"Plant    : {PLANT_NAME}")
print(f"Location : {LOCATION}")
print(f"Machine  : {raw['machine_id']}")
print("-" * 40)
print(f"{'Temperature':<20}{temperature} C")
print(f"{'Spindle speed':<20}{spindle_rpm} rpm")
print(f"{'Parts made':<20}{parts_made}")
print(f"{'Running now':<20}{is_running}")
print("-" * 40)

for label, value in (
    ("temperature", temperature),
    ("spindle_rpm", spindle_rpm),
    ("parts_made", parts_made),
    ("is_running", is_running),
):
    print(f"{label:<14}{str(value):<8}{type(value).__name__}")

print(f"\nTemperature is a whole number? {temperature.is_integer()}")
print(f"{'Reading is a number type?':<31}{isinstance(temperature, (int, float))}")
print(f"{'Within the safe limit?':<31}{temperature < SAFE_TEMP_C}")
print(f"{'Headroom left':<31}{round(SAFE_TEMP_C - temperature, 1)} C")

TARGET_PER_HOUR = 40
print(f"\nFull hours of output completed: {parts_made // TARGET_PER_HOUR}")
print(f"Parts into the current hour   : {parts_made % TARGET_PER_HOUR}")
print(f"Exact hours worth of output   : {parts_made / TARGET_PER_HOUR}")
