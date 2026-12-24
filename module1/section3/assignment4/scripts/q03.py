# Name: Prachi | Question 3 - Last week's sales register


def revenue(record):
    """Return the revenue earned by a single sales record tuple."""
    _, _, quantity, unit_price = record
    return quantity * unit_price


def best_record(sales):
    """Return the sales record with the highest revenue."""
    best = sales[0]
    for record in sales[1:]:
        if revenue(record) > revenue(best):
            best = record
    return best


# (date, item, quantity, unit_price)
SALES = [
    ("2026-07-20", "dal tadka", 34, 90),
    ("2026-07-20", "paneer butter masala", 21, 180),
    ("2026-07-21", "roti", 260, 12),
    ("2026-07-21", "paneer butter masala", 18, 180),
    ("2026-07-22", "jeera rice", 45, 70),
    ("2026-07-22", "gulab jamun", 60, 50),
]

total_revenue = 0
for date, item, qty, price in SALES:
    line_rev = revenue((date, item, qty, price))
    total_revenue += line_rev
    print(f"{date}  {item:<22}{qty:>4} x {price:>3}  = {line_rev:>6}")

print("-" * 55)
print(f"Total revenue: {total_revenue}")

top = best_record(SALES)
print(f"Best line        : {top[1]} on {top[0]} -> {revenue(top)}")

original = SALES[2]
temp = list(original)
temp[2] = 280
corrected = tuple(temp)

print(f"Before correction: {original}")
print(f"After correction : {corrected}")
print(f"Same object?     : {original is corrected}")
