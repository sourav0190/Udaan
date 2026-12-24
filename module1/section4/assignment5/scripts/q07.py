# Name: Prachi | Question 7 - The alarm logic

STREAM = [68.4, 70.1, 76.5, 77.2, 74.0, 69.8, 91.5, 92.0, 88.4, 70.2, 67.9]

WARN_AT = 75.0
TRIP_AT = 90.0
CONSECUTIVE_FOR_ALARM = 2

high_streak = 0
alarms = []
final_state = "NORMAL"

for idx, temp in enumerate(STREAM, start=1):
    if temp < 0 or temp > 200:
        print(f"  {idx}.  {temp} -> IGNORED (broken sensor)")
        continue

    if temp >= TRIP_AT:
        final_state = "TRIPPED"
        alarms.append((idx, temp, "TRIP"))
        print(f"  {idx}.  {temp} -> TRIPPED: machine cut off")
        break

    if temp >= WARN_AT:
        high_streak += 1
        if high_streak >= CONSECUTIVE_FOR_ALARM:
            final_state = "ALARM"
            alarms.append((idx, temp, "ALARM"))
        else:
            final_state = "WATCH"
    else:
        high_streak = 0
        final_state = "NORMAL"

    print(f"  {idx}.  {temp} -> {final_state} (streak {high_streak})")
else:
    # This block only runs if the loop finishes normally without hitting `break` (no trip occurred).
    print("Stream finished without a trip.")

print(f"\nAlarms raised: {alarms}")
print(f"Final state  : {final_state}")

cool_temp = 92.0
minutes = 0
while cool_temp >= WARN_AT:
    cool_temp -= 4.5
    minutes += 1
    if minutes > 30:
        break
print(f"Cooled to {cool_temp:.1f} C in {minutes} minutes")

plan = {
    "CNC-01": {"morning": "check", "evening": "check"},
    "PRESS-01": {"morning": "skip"},
}
for machine, shifts in plan.items():
    for shift, action in shifts.items():
        print(f"{machine} {shift:<8} -> {action}")
