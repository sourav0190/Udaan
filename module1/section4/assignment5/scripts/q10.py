# Name: Sourav | Question 10 - The end of shift report

import collections
import math
import random
import statistics
from datetime import datetime, timedelta

FMT = "%Y-%m-%d %H:%M"


def simulate_stops(count):
    """Simulate unplanned machine stops sorted chronologically."""
    stops = []
    for _ in range(count):
        minute = random.randint(5, 475)
        machine = random.choice(MACHINES)
        fault = random.choice(FAULTS)
        duration = random.randint(2, 25)
        timestamp = SHIFT_START + timedelta(minutes=minute)
        stops.append((timestamp, machine, fault, duration))
    return sorted(stops, key=lambda item: item[0])


def shift_length(start, hours=8):
    """Return the shift end datetime and total duration in minutes."""
    minutes = hours * 60
    return start + timedelta(minutes=minutes), minutes


SHIFT_START = datetime.strptime("2026-07-27 09:00", FMT)

MACHINES = ["CNC-01", "CNC-02", "PRESS-01"]
FAULTS = ["E07", "E12", "E31", "E88"]

# Simulate 12 stops for an 8 hour shift, and seed with 7 before anything else.
random.seed(7)
stops = simulate_stops(12)
shift_end, shift_minutes = shift_length(SHIFT_START, hours=8)

print("SHIFT REPORT")
print(f"  Date   : {SHIFT_START.strftime('%A, %d %B %Y')}")
print(f"  Timing : {SHIFT_START.strftime('%H:%M')} to {shift_end.strftime('%H:%M')} ({shift_minutes} minutes)\n")

print("UNPLANNED STOPS")
for ts, machine, fault, duration in stops:
    print(f"  {ts.strftime('%H:%M')}  {machine:<10}{fault:<5}{duration:>2} min")

durations = [s[3] for s in stops]
total_lost = sum(durations)
print("\nDOWNTIME STATISTICS")
print(f"  Stops         : {len(stops)}")
print(f"  Total lost    : {total_lost} minutes")
print(f"  Mean          : {round(statistics.mean(durations), 2)}")
print(f"  Median        : {float(statistics.median(durations))}")
print(f"  Longest       : {max(durations)}")
print(f"  Spread (stdev): {round(statistics.stdev(durations), 2)}")

fault_counts = collections.Counter(s[2] for s in stops)
machine_downtime = collections.defaultdict(int)
for _, machine, _, duration in stops:
    machine_downtime[machine] += duration

sorted_dt = dict(sorted(machine_downtime.items()))
worst_machine = max(sorted_dt, key=lambda m: sorted_dt[m])
worst_lost = sorted_dt[worst_machine]
worst_pct = worst_lost / shift_minutes * 100
efficiency = math.floor(100 - worst_pct)

print(f"\nMost frequent faults: {fault_counts.most_common(2)}")
print(f"Downtime per machine: {sorted_dt}")
print(f"\nWorst machine: {worst_machine}, lost {worst_lost} minutes ({worst_pct:.1f}% of the shift)")
print(f"Full maintenance hours to book: {math.ceil(total_lost / 60)}")
print(f"Spare kits to order (1 per 3 stops): {math.ceil(len(stops) / 3)}")
print(f"Rounded down efficiency: {efficiency} %")
