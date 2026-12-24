# Name: Sourav | Question 15 (File 2) - Using your own module from another file

import billing_utils
from billing_utils import grand_total, GST_RATE

ORDERS = {
    "A101": {"roti": 4, "dal tadka": 1},
    "A102": {"paneer butter masala": 2, "jeera rice": 2, "gulab jamun": 2},
    "A103": {"salad": 1},
}

# __name__ is "__main__" when this script is run directly, whereas an imported
# module's __name__ is its module name ("billing_utils"), so its self-test does not run.
print("This file is running as:", __name__)
print("Imported module name   :", billing_utils.__name__)
print("GST rate from module   :", GST_RATE, "percent\n")

day_total = 0
for oid, order in ORDERS.items():
    food = billing_utils.item_total(order)
    payable = grand_total(order)
    day_total += payable
    print(f"{oid}  food {food:<6} delivery {billing_utils.delivery_charge(food):<4} payable {payable}")

print("\nCollection for the day:", round(day_total, 2))

public_names = [name for name in dir(billing_utils) if not name.startswith("_")]
print("What billing_utils offers:", public_names)
