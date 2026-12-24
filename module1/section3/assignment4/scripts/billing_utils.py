"""Billing utility constants and helper functions for Annapurna Tiffin Service."""

# Name: Prachi | Question 15 (File 1) - Reusable billing module

GST_RATE = 5
DELIVERY_FEE = 30
FREE_DELIVERY_ABOVE = 500

MENU = {
    "dal tadka": 90,
    "paneer butter masala": 180,
    "jeera rice": 70,
    "roti": 12,
    "salad": 40,
    "gulab jamun": 50,
}


def item_total(order):
    """Calculate the total food price for an order dictionary before tax and delivery."""
    return sum(MENU[item] * qty for item, qty in order.items())


def add_gst(amount, rate=GST_RATE):
    """Return the given amount with GST added at the specified percentage rate."""
    return round(amount * (1 + rate / 100), 2)


def delivery_charge(amount):
    """Return 0 for orders above FREE_DELIVERY_ABOVE, otherwise DELIVERY_FEE."""
    return 0 if amount > FREE_DELIVERY_ABOVE else DELIVERY_FEE


def grand_total(order):
    """Return the final payable amount including GST and applicable delivery charge."""
    food = item_total(order)
    return round(add_gst(food) + delivery_charge(food), 2)


if __name__ == "__main__":
    sample_order = {"roti": 4, "dal tadka": 1}
    food = item_total(sample_order)
    print("Self test of billing_utils")
    print(f"  food     : {food}")
    print(f"  with GST : {add_gst(food)}")
    print(f"  to pay   : {grand_total(sample_order)}")
