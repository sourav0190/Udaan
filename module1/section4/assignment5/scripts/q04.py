# Name: Prachi | Question 4 - The specification sheet


def describe(spec):
    """Unpack a machine specification tuple and return a readable description."""
    machine_id, model, year_installed, max_rpm, safe_temp_c = spec
    return f"{machine_id} is a {model} from {year_installed}, max {max_rpm} rpm, safe below {safe_temp_c} C"


def oldest_and_newest(specs):
    """Return the oldest and newest machine specification tuples by install year."""
    oldest = min(specs, key=lambda s: s[2])
    newest = max(specs, key=lambda s: s[2])
    return oldest, newest


# (machine_id, model, year_installed, max_rpm, safe_temp_c)
SPECS = [
    ("CNC-01", "Jyoti DX200", 2019, 8000, 75.0),
    ("CNC-02", "Jyoti DX200", 2021, 8000, 75.0),
    ("PRESS-01", "Rajesh H60", 2016, 1200, 60.0),
    ("LATHE-01", "HMT LB20", 2014, 3000, 65.0),
]

for spec in SPECS:
    print(describe(spec))

oldest, newest = oldest_and_newest(SPECS)
print(f"\nOldest machine : {oldest[0]} {oldest[2]}")
print(f"Newest machine : {newest[0]} {newest[2]}")

machine_id, model, year, *rest = SPECS[0]
print(f"\nStarred unpacking -> {machine_id} | {model} | {year} | rest: {rest}")

old_press = SPECS[2]
new_press = old_press[:3] + (1500,) + old_press[4:]
print("\nCan a spec be edited in place? No, so we rebuild it.")
print(f"Old: {old_press}")
print(f"New: {new_press}")

# Tuples are immutable and hashable, whereas lists are mutable and cannot be dictionary keys.
downtime = {
    ("CNC-01", "morning"): 12,
    ("CNC-02", "morning"): 20,
    ("PRESS-01", "evening"): 25,
}
print(f"\nDowntime lookup for CNC-01 morning: {downtime[('CNC-01', 'morning')]} minutes")
print(f"Total downtime logged             : {sum(downtime.values())} minutes")

models = tuple(spec[1] for spec in SPECS)
jyoti_count = sum(1 for m in models if m.startswith("Jyoti"))
print(f"\nModels tuple: {models}")
print(f"Jyoti machines counted: {jyoti_count}")
