# Name: Sourav | Question 11 - Simulating a day, then reading the ratings

import random
import statistics


def assign_riders(order_ids, riders):
    """Assign a randomly chosen rider to each order ID and return a dictionary."""
    return {oid: random.choice(riders) for oid in order_ids}


def simulate_ratings(count):
    """Generate weighted star ratings (5 to 1) favoring happy customers."""
    return random.choices([5, 4, 3, 2, 1], weights=[45, 30, 15, 7, 3], k=count)


def rating_report(ratings):
    """Return summary statistics (count, mean, median, mode, pstdev) for ratings."""
    return {
        "orders": len(ratings),
        "mean": round(statistics.mean(ratings), 2),
        "median": float(statistics.median(ratings)),
        "mode": statistics.mode(ratings),
        "spread": round(statistics.pstdev(ratings), 2),
    }


# Setting a fixed seed makes random results reproducible so anyone checking gets the same output.
random.seed(42)  # same seed = same result every run, so grading is easy

RIDERS = ["Suresh", "Farhan", "Imran", "Kavita", "Manoj"]
ORDER_IDS = [f"A{n}" for n in range(101, 121)]

# Weights for the ratings: 5 stars 45, 4 stars 30, 3 stars 15, 2 stars 7, 1 star 3.
# Pick 3 coupon winners, and one random prep delay between 2 and 12 minutes.
assignments = assign_riders(ORDER_IDS, RIDERS)
ratings = simulate_ratings(len(ORDER_IDS))

print("ORDER -> RIDER -> RATING")
for oid, rating in zip(ORDER_IDS, ratings):
    print(f" {oid}  {assignments[oid]:<8}{'*' * rating}")

print("\nDay report:", rating_report(ratings))

# random.sample picks unique orders without replacement so no order can win twice (unlike random.choice).
winners = random.sample(ORDER_IDS, 3)
delay = random.randint(2, 12)
print("Free dessert coupon winners:", winners)
print(f"Random prep delay for the next order: {delay} min")
