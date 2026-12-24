# Name: Prachi | Question 12 - Was the food actually on time?

from datetime import datetime, timedelta


def minutes_taken(placed_at, delivered_at):
    """Return the elapsed delivery time in whole minutes between two timestamps."""
    start = datetime.strptime(placed_at, FMT)
    end = datetime.strptime(delivered_at, FMT)
    return int((end - start).total_seconds() // 60)


def promised_time(placed_at, minutes=45):
    """Return the promised delivery datetime by adding minutes to placed_at."""
    return datetime.strptime(placed_at, FMT) + timedelta(minutes=minutes)


def compensation(delay_minutes):
    """Return 5 rupees per late minute capped at 100, or 0 if on time."""
    if delay_minutes <= 0:
        return 0
    return min(delay_minutes * 5, 100)


FMT = "%Y-%m-%d %H:%M"
PROMISE_MINUTES = 45

DELIVERIES = [
    ("A101", "2026-07-27 12:05", "2026-07-27 12:38"),
    ("A102", "2026-07-27 12:20", "2026-07-27 13:15"),
    ("A103", "2026-07-27 13:02", "2026-07-27 13:44"),
    ("A104", "2026-07-27 19:40", "2026-07-27 20:51"),
    ("A105", "2026-07-27 20:10", "2026-07-27 20:35"),
]

print(f"{'ORDER':<7}{'PLACED':<8}{'PROMISED':<10}{'TOOK':>6}{'LATE BY':>9}{'REFUND':>8}")
print("-" * 48)
total_refund = 0

for oid, placed_str, delivered_str in DELIVERIES:
    placed_dt = datetime.strptime(placed_str, FMT)
    promised_dt = promised_time(placed_str, PROMISE_MINUTES)
    took = minutes_taken(placed_str, delivered_str)
    delay = max(0, took - PROMISE_MINUTES)
    refund = compensation(delay)
    total_refund += refund
    print(
        f"{oid:<7}{placed_dt.strftime('%H:%M'):<8}{promised_dt.strftime('%H:%M'):<10}"
        f"{took:>4} m{delay:>7} m{refund:>8}"
    )

print("-" * 48)
print(f"Refund to be issued: {total_refund}")

report_date = datetime.strptime(DELIVERIES[0][1], FMT)
next_review = report_date + timedelta(days=7)
print(f"\nReport for: {report_date.strftime('%A, %d %B %Y')}")
print(f"Next weekly review on: {next_review.strftime('%d-%m-%Y')}")
