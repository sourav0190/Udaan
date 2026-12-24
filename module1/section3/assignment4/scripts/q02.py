# Name: Sourav | Question 2 - The menu and the bill


def calculate_bill(order, menu):
    """Compute itemized bill lines, subtotal, and unknown items for an order."""
    normalized_menu = {" ".join(item.lower().split()): price for item, price in menu.items()}
    lines = []
    unknown = []
    subtotal = 0

    for item, qty in order.items():
        key = " ".join(item.lower().split())
        if key in normalized_menu:
            unit_price = normalized_menu[key]
            line_total = qty * unit_price
            lines.append((key.title(), qty, unit_price, line_total))
            subtotal += line_total
        else:
            unknown.append(key)

    return {"lines": lines, "subtotal": subtotal, "unknown": unknown}


MENU = {
    "dal tadka": 90,
    "paneer butter masala": 180,
    "jeera rice": 70,
    "roti": 12,
    "salad": 40,
    "gulab jamun": 50,
}

order = {"Roti": 4, "dal tadka": 1, "Jeera Rice": 1, "chicken biryani": 2, "gulab jamun": 2}

bill = calculate_bill(order, MENU)

print("ANNAPURNA TIFFIN - BILL")
print("-" * 45)
for name, qty, price, total in bill["lines"]:
    print(f"{name:<24}{qty:>2} x {price:>4} = {total:>6}")
print("-" * 45)
print(f"{'SUBTOTAL':<34}{bill['subtotal']:>6}")

if bill["unknown"]:
    print(f"\nNot on the menu (please remove): {', '.join(bill['unknown'])}")
