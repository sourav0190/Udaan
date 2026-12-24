# Name: Prachi | Question 13 - Month end numbers in five lines instead of fifty

from collections import Counter, defaultdict, deque, namedtuple

Order = namedtuple("Order", ["oid", "area", "item", "amount"])

ORDERS = [
    Order("A101", "Green Park", "dal tadka", 90),
    Order("A102", "Saket", "paneer butter masala", 180),
    Order("A103", "Green Park", "roti", 48),
    Order("A104", "Dwarka", "dal tadka", 90),
    Order("A105", "Saket", "dal tadka", 90),
    Order("A106", "Green Park", "gulab jamun", 100),
    Order("A107", "Dwarka", "paneer butter masala", 180),
    Order("A108", "Saket", "dal tadka", 90),
    Order("A109", "Green Park", "jeera rice", 70),
    Order("A110", "Saket", "roti", 36),
]

last_month = Counter({"dal tadka": 5, "roti": 3, "kheer": 2})

this_month = Counter(order.item for order in ORDERS)
print("Top 3 dishes:")
for dish, count in this_month.most_common(3):
    print(f"  {dish:<22}{count} orders")

by_area = defaultdict(list)
for order in ORDERS:
    by_area[order.area].append(order)

print("\nArea wise business:")
for area, area_orders in by_area.items():
    area_revenue = sum(o.amount for o in area_orders)
    print(f"  {area:<12}{len(area_orders)} orders   revenue {area_revenue}")

first = ORDERS[0]
print(f"\nOrder {first.oid} from {first.area}: {first.item} for {first.amount}")

display = deque((order.oid for order in ORDERS), maxlen=4)
print(f"Last 4 orders on the kitchen display: {list(display)}")

growth = this_month - last_month
print(f"Change vs last month: {dict(growth)}")
