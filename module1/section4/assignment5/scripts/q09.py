# Name: Prachi | Question 9 - Costing an assembly inside an assembly

from functools import reduce


def cost_of(component):
    """Recursively compute the total cost of a bought part or nested assembly."""
    if component in PART_COST:
        return PART_COST[component]
    return sum(cost_of(child) * qty for child, qty in BOM[component])


def raw_parts(component, quantity=1):
    """Recursively flatten an assembly into a dictionary of bought part counts."""
    if component in PART_COST:
        return {component: quantity}
    totals = {}
    for child, child_qty in BOM[component]:
        sub_parts = raw_parts(child, quantity * child_qty)
        for part, count in sub_parts.items():
            totals[part] = totals.get(part, 0) + count
    return totals


def depth(component):
    """Recursively compute how many assembly levels deep a component goes."""
    if component in PART_COST:
        return 0
    return 1 + max(depth(child) for child, _ in BOM[component])


PART_COST = {
    "steel blank": 45.0,
    "bearing": 120.0,
    "oil seal": 30.0,
    "bolt": 4.5,
    "washer": 1.5,
    "gear tooth insert": 18.0,
}

# An assembly is a list of (component, quantity). A component may itself be an assembly.
BOM = {
    "hub": [("steel blank", 1), ("bolt", 6), ("washer", 6)],
    "bearing pack": [("bearing", 2), ("oil seal", 2)],
    "gearbox": [("hub", 2), ("bearing pack", 1), ("gear tooth insert", 12), ("bolt", 8)],
}

for assembly in BOM:
    print(f"{assembly:<14}cost {cost_of(assembly):>7.2f}   levels {depth(assembly)}")

parts_needed = raw_parts("gearbox")
print("\nA gearbox really needs:")
for part in sorted(parts_needed):
    qty = parts_needed[part]
    unit = PART_COST[part]
    print(f"  {part:<20}{qty:>2} x {unit:>6.2f} = {qty * unit:>8.2f}")

line_costs = list(map(lambda item: (item[0], item[1] * PART_COST[item[0]]), sorted(parts_needed.items())))
above_100 = list(filter(lambda item: item[1] > 100, line_costs))
costliest = sorted(line_costs, key=lambda item: item[1], reverse=True)[0]
reduce_total = reduce(lambda acc, item: acc + item[1], line_costs, 0.0)
recursive_total = cost_of("gearbox")

print(f"\nLines above 100 rupees: {above_100}")
print(f"Costliest line        : {costliest}")
print(f"Total (reduce)        : {reduce_total}")
print(f"Total (recursion)     : {recursive_total}")
print(f"Both methods agree    : {reduce_total == recursive_total}")
