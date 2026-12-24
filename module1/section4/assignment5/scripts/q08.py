# Name: Sourav | Question 8 - The shift performance calculator


def availability(planned_minutes, downtime_minutes):
    """Return the fraction of planned time the machine was available to run."""
    return (planned_minutes - downtime_minutes) / planned_minutes


def performance(parts_made, run_minutes, ideal_rate=1.2):
    """Return actual output divided by ideal output for the active run minutes."""
    return parts_made / (ideal_rate * run_minutes)


def quality(parts_made, rejected):
    """Return the fraction of produced parts that passed inspection."""
    return (parts_made - rejected) / parts_made


def oee(planned_minutes, downtime_minutes, parts_made, rejected, ideal_rate=1.2):
    """Overall Equipment Effectiveness = availability x performance x quality."""
    run_minutes = planned_minutes - downtime_minutes
    avail = availability(planned_minutes, downtime_minutes)
    perf = performance(parts_made, run_minutes, ideal_rate=ideal_rate)
    qual = quality(parts_made, rejected)
    return avail, perf, qual, avail * perf * qual


def as_percent(value):
    """Format a ratio between 0 and 1 as a percentage string with two decimals."""
    return f"{value * 100:.2f}%"


def shift_report(machine, *operators, **details):
    """Format a one-line shift summary accepting any number of operators and options."""
    shift = details.get("shift", "morning")
    supervisor = details.get("supervisor", "not assigned")
    note = details.get("note", "-")
    ops_text = ", ".join(operators) if operators else "none"
    return f"{machine} | {shift} shift | operators: {ops_text} | supervisor: {supervisor} | note: {note}"


# Call the calculator with these numbers:
# CNC-01   planned 480 min, downtime 45 min, 312 parts, 7 rejected, default ideal rate
# PRESS-01 planned 480 min, downtime 90 min, 140 parts, 3 rejected, ideal_rate=0.4

a, p, q, score = oee(480, 45, 312, 7)
a2, p2, q2, score2 = oee(480, 90, 140, 3, ideal_rate=0.4)

print("CNC-01 morning shift")
print(f"  Availability: {as_percent(a)}")
print(f"  Performance : {as_percent(p)}")
print(f"  Quality     : {as_percent(q)}")
print(f"  OEE         : {as_percent(score)}")

print(f"\nPRESS-01 morning shift OEE: {as_percent(score2)}\n")

# And call the shift report exactly these four ways:
print(shift_report("CNC-01", "Ramesh", "Salim", shift="morning", supervisor="Harpreet"))
print(shift_report("PRESS-01", "Devi", note="belt replaced at 11:20"))
print(shift_report("LATHE-01"))
team = ["Joseph", "Anil"]
extra = {"shift": "night", "supervisor": "Harpreet", "note": "trial run"}
print(shift_report("CNC-02", *team, **extra))

print(f"\nDocstring of oee: {oee.__doc__.splitlines()[0]}")
