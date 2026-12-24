# Name: Sourav | Question 13 - Turning a machine into an object


class Machine:
    """Represent a shop-floor machine with running state, production count, and temperature log."""

    plant_name = "Shakti Gears Pvt. Ltd."
    count = 0

    def __init__(self, machine_id, model, safe_temp=75.0):
        """Initialize a machine instance with its ID, model, and safe temperature limit."""
        self.machine_id = machine_id
        self.model = model
        self.safe_temp = safe_temp
        self.readings = []
        self.parts_made = 0
        self.running = False
        Machine.count += 1

    def start(self):
        """Start the machine and return a confirmation message."""
        self.running = True
        return f"{self.machine_id} started"

    def stop(self):
        """Stop the machine and return a confirmation message."""
        self.running = False
        return f"{self.machine_id} stopped"

    def add_reading(self, temp):
        """Record a temperature reading and return True if it exceeded safe_temp."""
        self.readings.append(temp)
        return temp > self.safe_temp

    def produce(self, count):
        """Add produced parts if the machine is running; otherwise refuse."""
        if not self.running:
            return f"{self.machine_id} is not running, nothing produced"
        self.parts_made += count
        return f"{self.machine_id} produced {count} parts"

    def average_temp(self):
        """Return the mean recorded temperature rounded to two decimals, or 0.0 if empty."""
        if not self.readings:
            return 0.0
        return round(sum(self.readings) / len(self.readings), 2)

    def is_overheating(self):
        """Return True if any recorded temperature exceeded the safe limit."""
        return any(temp > self.safe_temp for temp in self.readings)

    def summary(self):
        """Return a one-line status summary for the machine."""
        return (
            f"{self.machine_id} ({self.model}) | parts {self.parts_made} "
            f"| avg {self.average_temp()} C | overheating: {self.is_overheating()}"
        )

    def __str__(self):
        """Return a readable string representation showing machine state."""
        state = "running" if self.running else "stopped"
        return f"<Machine {self.machine_id} {self.model}, {state}>"


cnc1 = Machine("CNC-01", "Jyoti DX200")
cnc2 = Machine("CNC-02", "Jyoti DX200")
press = Machine("PRESS-01", "Rajesh H60", safe_temp=60.0)

print(cnc1.start())
print(press.start())
print(cnc2.produce(50))  # not started yet
print(cnc1.produce(312))
print(press.produce(140))

for temp in [68.4, 70.1, 76.5]:
    cnc1.add_reading(temp)
for temp in [55.1, 58.7, 62.4]:
    press.add_reading(temp)

print()
for machine in (cnc1, press, cnc2):
    print(machine.summary())

print(f"\nprint(cnc1) uses __str__ -> {cnc1}")
print(f"Machines created so far   : {Machine.count}")
print(f"Plant name from the class : {Machine.plant_name}")
print(f"Plant name from an object : {cnc1.plant_name}")
print(f"Are the reading lists separate? {cnc1.readings is not press.readings}")
print(f"  cnc1 readings : {cnc1.readings}")
print(f"  press readings: {press.readings}")

print(f"\nType of cnc1        : {type(cnc1).__name__}")
print(f"Is cnc1 a Machine?  : {isinstance(cnc1, Machine)}")
print(f"Its own attributes  : {sorted(vars(cnc1).keys())}")
