# Name: Sourav | Question 2 - Reading one raw sensor line


def parse_line(line):
    """Parse a pipe-separated raw sensor string into a cleaned reading dictionary."""
    parts = [field.strip() for field in line.strip().split("|")]
    timestamp = parts[0]
    return {
        "date": timestamp[:10],
        "time": timestamp[11:],
        "machine": parts[1].upper(),
        "kind": parts[2].lower(),
        "value": float(parts[3]),
        "status": parts[4].upper(),
    }


def banner(reading):
    """Format a parsed sensor reading dictionary as an aligned status line."""
    return (
        f"[{reading['time']}] {reading['machine']} "
        f"{reading['kind']:<14}{reading['value']:>6.1f}  {reading['status']}"
    )


RAW_LINES = [
    "2026-07-27 09:15|CNC-01|TEMP|68.4|OK",
    "2026-07-27 09:20|cnc-02 |temp| 81.7 |HIGH",
    "  2026-07-27 09:25|PRESS-01|VIBRATION|3.2|OK  ",
    "2026-07-27 09:30|CNC-01|TEMP|91.5|CRITICAL",
]

print("SENSOR FEED")
print("=" * 46)
for raw_line in RAW_LINES:
    print(banner(parse_line(raw_line)))

sample = RAW_LINES[-1].strip()
fields = sample.split("|")
machine_part = fields[1]
last_field = sample.rsplit("|", 1)[1]
machine_num = machine_part.split("-")[1]
rebuilt_csv = ",".join(fields)
padded_id = machine_part.replace("-", "-").strip()
alarm_text = "critical alarm raised".title()

print(f"\nOriginal        : {sample!r}")
print(f"Length          : {len(sample)}")
print(f"Starts with 2026? {sample.startswith('2026')}")
print(f"Contains CNC-01? {'CNC-01' in sample}")
print(f"Field count     : {sample.count('|') + 1}")
print(f"Machine part    : {machine_part}")
print(f"Last field      : {last_field}")
print(f"Machine number  : {machine_num}")
print(f"Rebuilt as CSV  : {rebuilt_csv}")
print(f"Padded id       : {padded_id}")
print(f"Title cased     : {alarm_text}")
