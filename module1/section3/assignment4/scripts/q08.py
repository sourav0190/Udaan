# Name: Sourav | Question 8 - The rider leaderboard

from functools import reduce

RIDERS = [
    {"name": "Suresh", "deliveries": 142, "rating": 4.7, "active": True},
    {"name": "Farhan", "deliveries": 168, "rating": 4.9, "active": True},
    {"name": "Deepak", "deliveries": 95, "rating": 4.9, "active": False},
    {"name": "Imran", "deliveries": 187, "rating": 4.4, "active": True},
    {"name": "Kavita", "deliveries": 121, "rating": 4.9, "active": True},
    {"name": "Manoj", "deliveries": 76, "rating": 3.8, "active": True},
]

active_riders = list(filter(lambda r: r["active"], RIDERS))
leaderboard = sorted(active_riders, key=lambda r: (-r["rating"], -r["deliveries"]))
top_three = list(map(lambda r: r["name"], leaderboard[:3]))
total_deliveries = reduce(lambda acc, r: acc + r["deliveries"], active_riders, 0)
incentives = list(
    map(
        lambda r: (r["name"], r["deliveries"] * (8 if r["rating"] >= 4.5 else 4)),
        active_riders,
    )
)
needs_training = list(
    map(lambda r: r["name"], filter(lambda r: r["rating"] < 4.0, RIDERS))
)

print("LEADERBOARD (active riders)")
for rank, rider in enumerate(leaderboard, start=1):
    print(f"  {rank}. {rider['name']:<8}{rider['rating']:.1f}  {rider['deliveries']} deliveries")

print(f"\nBonus goes to: {', '.join(top_three)}")
print(f"Total deliveries by active riders: {total_deliveries}")
print(f"Incentive payout: {incentives}")
print(f"Needs training  : {needs_training}")
