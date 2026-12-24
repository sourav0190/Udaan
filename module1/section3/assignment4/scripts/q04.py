# Name: Sourav | Question 4 - Comparing the two branches


def show_set(label, items):
    """Print a label, the count of items, and the sorted items separated by commas."""
    print(f"{label:<26}({len(items)}) {', '.join(sorted(items))}")


hauz_khas = {"dal tadka", "paneer butter masala", "jeera rice", "roti", "salad", "gulab jamun"}
karol_bagh = {"dal tadka", "chole", "jeera rice", "roti", "rajma", "kheer"}

core = {"dal tadka", "roti", "jeera rice"}

both = hauz_khas & karol_bagh
only_hk = hauz_khas - karol_bagh
only_kb = karol_bagh - hauz_khas
combined = hauz_khas | karol_bagh
not_shared = hauz_khas ^ karol_bagh

show_set("Sold at both branches", both)
show_set("Only at Hauz Khas", only_hk)
show_set("Only at Karol Bagh", only_kb)
show_set("Full combined menu", combined)
show_set("Not shared by both", not_shared)

print()
print(f"Is the core menu present at both branches? {core.issubset(both)}")
print(f"Do the two branches sell nothing in common? {hauz_khas.isdisjoint(karol_bagh)}")
