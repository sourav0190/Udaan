# Name: Prachi | Question 11 - Surviving a dirty sensor feed


def parse_row(row):
    """Split a sensor row and convert fields, raising ValueError on impossible temperatures."""
    parts = row.split("|")
    time_str = parts[0]
    machine = parts[1]
    temp = float(parts[2])
    qty = int(parts[3])
    if temp < -10 or temp > 200:
        raise ValueError(f"temperature {temp} is outside the sensor range")
    return time_str, machine, temp, qty


def average_temp(rows):
    """Return average temperature across accepted rows, or None if the list is empty."""
    try:
        return round(sum(row[2] for row in rows) / len(rows), 2)
    except ZeroDivisionError:
        return None
    finally:
        # finally always runs right before the function finishes, even when returning early.
        print("(average_temp finished, finally always runs)")


RAW_ROWS = [
    "09:15|CNC-01|68.4|300",
    "09:20|CNC-02|abc|280",          # value is not a number
    "09:25|PRESS-01|55.1|0",         # zero parts, a division waiting to fail
    "09:30|CNC-01|91.5",             # a field is missing
    "09:35|GRINDER-9|70.0|150",      # machine not in the registry
    "09:40|CNC-02|412.0|260",        # physically impossible temperature
    "09:45|PRESS-01|58.7|140",
]

SAFE_LIMIT = {"CNC-01": 75.0, "CNC-02": 75.0, "PRESS-01": 60.0}

accepted = []
rejected = []

for row in RAW_ROWS:
    try:
        time_str, machine, temp, qty = parse_row(row)
        limit = SAFE_LIMIT[machine]
        cycle_time = round(28800 / qty, 1)
    except ValueError as err:
        rejected.append((row, f"bad number: {err}"))
    except IndexError:
        rejected.append((row, "a field is missing"))
    except KeyError as err:
        rejected.append((row, f"unknown machine {err}"))
    except ZeroDivisionError:
        rejected.append((row, "zero parts, cannot compute cycle time"))
    else:
        status = "OK" if temp <= limit else "HIGH"
        accepted.append((time_str, machine, temp, qty, cycle_time, status))
    finally:
        # This block always executes after try/except/else, whether the row passed or failed.
        pass

print("ACCEPTED ROWS")
for time_str, machine, temp, qty, cycle_time, status in accepted:
    print(f"  {time_str}  {machine:<10}{temp:>5.1f} C  {qty:>4} parts  {cycle_time:>6.1f} s/part  {status}")

print("\nREJECTED ROWS")
for raw_row, reason in rejected:
    print(f"  {raw_row:<26} -> {reason}")

print(f"\n{len(accepted)} accepted, {len(rejected)} rejected out of {len(RAW_ROWS)}")

avg_valid = average_temp(accepted)
print(f"Average temperature: {avg_valid}")
avg_empty = average_temp([])
print(f"Average of nothing : {avg_empty}")
