# Name: Sourav | Question 14 - Different machines, one common interface


class Machine:
    """Base class representing a generic shop-floor machine."""

    def __init__(self, machine_id, model, safe_temp=75.0):
        """Initialize common machine details and runtime hours."""
        self.machine_id = machine_id
        self.model = model
        self.safe_temp = safe_temp
        self.hours_run = 0

    def run(self, hours):
        """Add operating hours to the machine's total runtime."""
        self.hours_run += hours

    def service_interval(self):
        """Return the default maintenance interval in operating hours."""
        return 500

    def service_due_in(self):
        """Return how many hours remain until the next scheduled service."""
        interval = self.service_interval()
        return interval - (self.hours_run % interval)

    def daily_check(self):
        """Return the common daily inspection checklist items."""
        return ["clean the guards", "check the oil level"]

    def describe(self):
        """Return a readable description of the machine and its runtime."""
        return f"{self.machine_id} ({self.model}), run {self.hours_run} h"

    def __str__(self):
        """Return a concise label using the actual runtime class name."""
        return f"<{type(self).__name__} {self.machine_id}>"


class CNCMachine(Machine):
    """Specialized CNC machine with a spindle speed rating and tool magazine."""

    def __init__(self, machine_id, model, spindle_rpm, tools, safe_temp=75.0):
        """Initialize a CNC machine by delegating common setup to Machine."""
        super().__init__(machine_id, model, safe_temp=safe_temp)
        self.spindle_rpm = spindle_rpm
        self.tools = tools

    def service_interval(self):
        """Return the shorter CNC maintenance interval in hours."""
        return 300

    def daily_check(self):
        """Extend the base daily checklist with CNC-specific checks."""
        return super().daily_check() + ["check tool offsets", "check coolant flow"]

    def describe(self):
        """Extend the base description with spindle speed and tool count."""
        return f"{super().describe()}, spindle {self.spindle_rpm} rpm, {len(self.tools)} tools"


class PressMachine(Machine):
    """Specialized hydraulic press rated in tonnes."""

    def __init__(self, machine_id, model, tonnage, safe_temp=60.0):
        """Initialize a press machine with tonnage and lower default safe temperature."""
        super().__init__(machine_id, model, safe_temp=safe_temp)
        self.tonnage = tonnage

    def service_interval(self):
        """Return the press maintenance interval in hours."""
        return 750

    def daily_check(self):
        """Extend the base daily checklist with hydraulic press checks."""
        return super().daily_check() + ["check hydraulic pressure", "check die alignment"]

    def describe(self):
        """Extend the base description with press tonnage."""
        return f"{super().describe()}, {self.tonnage} tonne press"


floor = [
    CNCMachine("CNC-01", "Jyoti DX200", 8000, ["T1", "T2", "T3", "T4"]),
    CNCMachine("CNC-02", "Jyoti DX200", 8000, ["T1", "T2"]),
    PressMachine("PRESS-01", "Rajesh H60", 60),
    Machine("LATHE-01", "HMT LB20", safe_temp=65.0),
]

hours = [820, 140, 700, 460]

for machine, hrs in zip(floor, hours):
    machine.run(hrs)

print("THE SHOP FLOOR")
for machine in floor:
    print(f"  {machine.describe()}")

print("\nSERVICE PLANNING")
for machine in floor:
    print(f"  {machine.machine_id:<10}interval {machine.service_interval():>3} h   due in {machine.service_due_in():>3} h")

print("\nDAILY CHECKLIST")
for machine in floor:
    print(f"  {machine.machine_id}: {', '.join(machine.daily_check())}")

cnc = floor[0]
lathe = floor[-1]
chain = " -> ".join(cls.__name__ for cls in CNCMachine.__mro__ if cls is not object)

print("\nRELATIONSHIPS")
print(f"  str(cnc)                      : {cnc}")
print(f"  Is CNC-01 a CNCMachine?       : {isinstance(cnc, CNCMachine)}")
print(f"  Is CNC-01 also a Machine?     : {isinstance(cnc, Machine)}")
print(f"  Is LATHE-01 a CNCMachine?     : {isinstance(lathe, CNCMachine)}")
print(f"  Is CNCMachine built on Machine? {issubclass(CNCMachine, Machine)}")
print(f"  Inheritance chain             : {chain}")

cnc_only = [m for m in floor if isinstance(m, CNCMachine)]
total_spindle = sum(m.spindle_rpm for m in cnc_only)
print(f"\nCNC machines only: {[m.machine_id for m in cnc_only]}")
print(f"Total spindle capacity: {total_spindle} rpm")
