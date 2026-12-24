# Name: Sourav | Question 9 - Combos that contain other combos

lookups = 0


def combo_price(name):
    """Recursively calculate the total price of a menu item or combo."""
    global lookups
    lookups += 1
    if name in MENU:
        return MENU[name]
    return sum(combo_price(part) for part in COMBOS[name])


def count_items(name):
    """Recursively count the number of individual plates in a menu item or combo."""
    if name in MENU:
        return 1
    return sum(count_items(part) for part in COMBOS[name])


def show_tree(name, level=0):
    """Recursively print a combo and its nested items as an indented tree."""
    indent = "  " * level
    print(f"{indent}- {name} ({combo_price(name)})")
    if name in COMBOS:
        for part in COMBOS[name]:
            show_tree(part, level + 1)


MENU = {
    "dal tadka": 90,
    "paneer butter masala": 180,
    "jeera rice": 70,
    "roti": 12,
    "salad": 40,
    "gulab jamun": 50,
    "kheer": 60,
}

COMBOS = {
    "Mini Thali": ["dal tadka", "roti", "roti", "salad"],
    "Sweet Box": ["gulab jamun", "gulab jamun", "kheer"],
    "Family Feast": ["Mini Thali", "Mini Thali", "paneer butter masala", "Sweet Box"],
}

for combo_name in COMBOS:
    print(f"{combo_name:<15}price = {combo_price(combo_name):<5}plates = {count_items(combo_name)}")

print("\nWhat is inside the Family Feast")
show_tree("Family Feast")
print(f"\nPrice lookups performed: {lookups}")
