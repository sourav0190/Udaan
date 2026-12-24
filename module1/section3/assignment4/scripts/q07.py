# Name: Sourav | Question 7 - One order function for every kind of order


def place_order(customer, *items, **options):
    """Build an order summary dictionary with optional branch, packing, note, and priority."""
    branch = options.get("branch", "Hauz Khas")
    packing = options.get("packing", "normal")
    note = options.get("note", "-")
    priority = options.get("priority", False)

    total = sum(MENU[item] for item in items) + PACKING_CHARGE[packing]
    if priority:
        total += 40

    return {
        "customer": customer,
        "branch": branch,
        "items": list(items),
        "count": len(items),
        "note": note,
        "total": total,
    }


def print_order(order):
    """Print an order summary dictionary in a readable format."""
    print(f"{order['customer']} @ {order['branch']}")
    print(f"  items ({order['count']}): {', '.join(order['items'])}")
    print(f"  note : {order['note']}")
    print(f"  total: {order['total']}\n")


MENU = {"dal tadka": 90, "roti": 12, "jeera rice": 70, "gulab jamun": 50, "salad": 40}
PACKING_CHARGE = {"normal": 0, "eco": 15, "gift": 60}

# Call it exactly these four ways:
print_order(place_order("Rahul Sharma", "dal tadka", "roti", "roti"))
print_order(
    place_order(
        "Meera Devi",
        "jeera rice",
        "gulab jamun",
        branch="Karol Bagh",
        packing="gift",
        note="Birthday order",
    )
)
print_order(place_order("Ankit Kumar", "salad", priority=True, packing="eco"))
web_items = ["dal tadka", "jeera rice", "salad"]
web_options = {"branch": "Karol Bagh", "packing": "eco", "note": "No onion"}
print_order(place_order("Priya N Raghavan", *web_items, **web_options))
