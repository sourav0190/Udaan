"""PlantPulse core classes for machine monitoring, validation, and JSON persistence."""

# Name: Prachi | Question 15 (File 1) - PlantPulse module

import json
import os


class SensorError(Exception):
    """Raised when a sensor reading or safety limit is invalid or out of range."""


class Machine:
    """Represent a monitored shop-floor machine with encapsulated sensor readings."""

    def __init__(self, machine_id, model, safe_temp=75.0):
        """Initialize a machine with its ID, model, validated safe limit, and empty reading log."""
        self.machine_id = machine_id
        self.model = model
        self._safe_temp = 0.0
        self.safe_temp = safe_temp
        self._readings = []

    @property
    def readings(self):
        """Return recorded temperatures as a read-only tuple."""
        return tuple(self._readings)

    @property
    def latest(self):
        """Return the most recent temperature reading, or None if no readings exist."""
        return self._readings[-1] if self._readings else None

    @property
    def average(self):
        """Return the average temperature rounded to two decimals, or 0.0 if empty."""
        if not self._readings:
            return 0.0
        return round(sum(self._readings) / len(self._readings), 2)

    @property
    def safe_temp(self):
        """Return the machine's safe temperature limit in Celsius."""
        return self._safe_temp

    @safe_temp.setter
    def safe_temp(self, value):
        """Validate and update the machine's safe temperature limit."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{value!r} is not a number")
        if value <= 0 or value > 200:
            raise SensorError(f"safe limit {value} is not sensible")
        self._safe_temp = float(value)

    def add_reading(self, temp):
        """Validate and store a temperature reading; return True if above safe_temp."""
        if isinstance(temp, bool) or not isinstance(temp, (int, float)):
            raise ValueError(f"{temp!r} is not a number")
        if temp < -10 or temp > 200:
            raise SensorError(f"{temp} C is outside the sensor range")
        value = float(temp)
        self._readings.append(value)
        return value > self.safe_temp

    def status(self):
        """Return OK, HIGH, CRITICAL, or NO DATA based on the latest temperature."""
        if not self._readings:
            return "NO DATA"
        latest = self._readings[-1]
        if latest >= 90.0:
            return "CRITICAL"
        if latest > self.safe_temp:
            return "HIGH"
        return "OK"

    def to_dict(self):
        """Serialize the machine state into a JSON-friendly dictionary."""
        return {
            "machine_id": self.machine_id,
            "model": self.model,
            "safe_temp": self.safe_temp,
            "readings": list(self._readings),
        }

    @classmethod
    def from_dict(cls, data):
        """Construct a Machine instance from a serialized dictionary."""
        machine = cls(data["machine_id"], data["model"], safe_temp=data["safe_temp"])
        for temp in data.get("readings", []):
            machine.add_reading(temp)
        return machine

    @staticmethod
    def to_fahrenheit(celsius):
        """Convert a Celsius temperature value to Fahrenheit rounded to one decimal."""
        return round(celsius * 9 / 5 + 32, 1)

    def __len__(self):
        """Return the number of temperature readings recorded on this machine."""
        return len(self._readings)

    def __eq__(self, other):
        """Consider two machines equal when they share the same machine_id."""
        if not isinstance(other, Machine):
            return NotImplemented
        return self.machine_id == other.machine_id

    def __repr__(self):
        """Return a developer-friendly representation that describes the machine."""
        return f"Machine({self.machine_id!r}, {self.model!r}, safe_temp={self.safe_temp})"

    def __str__(self):
        """Return a concise status string for display on the monitoring board."""
        if self.latest is None:
            return f"{self.machine_id:<10}{'---':>7}  {self.status()}"
        return f"{self.machine_id:<10}{self.latest:>5.1f} C  {self.status()}"


class Plant:
    """Represent a plant composed of multiple monitored Machine instances."""

    def __init__(self, name):
        """Initialize a plant with its name and an empty machine collection."""
        self.name = name
        self._machines = {}

    def add(self, machine):
        """Register a Machine instance inside the plant by its machine_id."""
        self._machines[machine.machine_id] = machine

    def alerts(self):
        """Return IDs of machines currently reporting HIGH or CRITICAL status."""
        return [
            mid for mid, machine in self._machines.items()
            if machine.status() in ("HIGH", "CRITICAL")
        ]

    def save(self, path):
        """Save the plant name and all machines to a JSON file."""
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        payload = {
            "name": self.name,
            "machines": [machine.to_dict() for machine in self._machines.values()],
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)

    @classmethod
    def load(cls, path):
        """Load a plant and rebuild all Machine objects from a JSON file."""
        with open(path, "r", encoding="utf-8") as f:
            payload = json.load(f)
        plant = cls(payload["name"])
        for entry in payload["machines"]:
            plant.add(Machine.from_dict(entry))
        return plant

    def __len__(self):
        """Return the number of machines registered in the plant."""
        return len(self._machines)

    def __getitem__(self, machine_id):
        """Allow dictionary-style lookup of machines via plant[machine_id]."""
        return self._machines[machine_id]

    def __iter__(self):
        """Iterate over the Machine objects stored in the plant."""
        return iter(self._machines.values())


if __name__ == "__main__":
    demo = Machine("TEST-01", "Demo", safe_temp=70.0)
    demo.add_reading(72.5)
    print(f"self test: {demo} | {repr(demo)}")
