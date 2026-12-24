# Name: Sourav | Question 5 - The machine registry


def add_machine(reg, machine_id, operator, shift, parts=0, status="idle"):
    """Insert a new machine record dictionary into the plant registry."""
    reg[machine_id] = {
        "operator": operator,
        "shift": shift,
        "parts": parts,
        "status": status,
    }


def total_parts(reg):
    """Return the combined parts count across all machines in the registry."""
    return sum(info["parts"] for info in reg.values())


registry = {
    "CNC-01": {"operator": "Ramesh", "shift": "morning", "parts": 312, "status": "running"},
    "CNC-02": {"operator": "Salim", "shift": "morning", "parts": 289, "status": "running"},
    "PRESS-01": {"operator": "Devi", "shift": "morning", "parts": 140, "status": "stopped"},
}

add_machine(registry, "LATHE-01", "Joseph", "morning", parts=95)
print(f"Machines in the registry: {list(registry.keys())}")
print(f"Total parts this shift  : {total_parts(registry)}\n")

print("SHIFT BOARD")
print(f"{'MACHINE':<10}{'OPERATOR':<12}{'PARTS':>5}   STATUS")
for mid, info in registry.items():
    print(f"{mid:<10}{info['operator']:<12}{info['parts']:>5}   {info['status']}")

print(f"\nOperator of CNC-01     : {registry['CNC-01']['operator']}")
print(f"Operator of GRINDER-01 : {registry.get('GRINDER-01', {'operator': 'not installed'})['operator']}")

registry["PRESS-01"]["status"] = "running"
registry["CNC-01"]["parts"] += 18
registry["CNC-01"].setdefault("alerts", []).append("temp high")
# Second setdefault call demonstrates it preserves the existing list without overwriting it
registry["CNC-01"].setdefault("alerts", [])
print(f"\nCNC-01 after the update: {registry['CNC-01']}")

removed = registry.pop("LATHE-01")
print(f"Removed LATHE-01       : {removed['operator']} {removed['parts']}")

parts_map = {mid: info["parts"] for mid, info in registry.items()}
best_id = max(parts_map, key=lambda mid: parts_map[mid])
stopped = [mid for mid, info in registry.items() if info["status"] == "stopped"]

print(f"\nParts per machine      : {parts_map}")
print(f"Best performer         : {best_id} {parts_map[best_id]}")
print(f"Machines still stopped : {stopped}")
