# Name: Sourav | Question 15 (File 2) - PlantPulse runner script

import os

from plantpulse import Machine, Plant, SensorError

plant = Plant("Shakti Gears Pvt. Ltd.")
plant.add(Machine("CNC-01", "Jyoti DX200"))
plant.add(Machine("CNC-02", "Jyoti DX200"))
plant.add(Machine("PRESS-01", "Rajesh H60", safe_temp=60.0))

FEED = [
    ("CNC-01", 68.4), ("CNC-02", 71.2), ("PRESS-01", 55.1),
    ("CNC-01", 91.5), ("CNC-02", 76.8), ("PRESS-01", 999.0),
    ("CNC-01", "hot"),
]

print("FEEDING THE SENSOR DATA")
for machine_id, value in FEED:
    machine = plant[machine_id]
    try:
        over_limit = machine.add_reading(value)
    except SensorError as err:
        print(f"  rejected -> {machine_id}: {err}")
    except ValueError as err:
        print(f"  rejected -> {machine_id}: {err}")
    else:
        note = "over the limit" if over_limit else "fine"
        print(f"  accepted -> {machine_id} {value} C, {note}")

print("\nBOARD")
for machine in plant:
    print(f"  {machine}")

cnc = plant["CNC-01"]
print(f"\nMachines in the plant : {len(plant)}")
print(f"Readings on CNC-01    : {len(cnc)}")
print(f"CNC-01 average        : {cnc.average}")
print(f"CNC-01 in Fahrenheit  : {Machine.to_fahrenheit(cnc.average)}")
print(f"Machines needing help : {plant.alerts()}")

print("\nENCAPSULATION CHECKS")
print(f"  readings property gives: {type(cnc.readings).__name__} {cnc.readings}")
try:
    cnc.readings.append(50.0)
except AttributeError as err:
    print(f"  cannot append to it    : {err}")

try:
    cnc.safe_temp = -5
except SensorError as err:
    print(f"  cannot set a bad limit : {err}")

same_id_copy = Machine("CNC-01", "Jyoti DX200")
print("\nOBJECT IDENTITY")
print(f"  repr(cnc)          : {repr(cnc)}")
print(f"  Same id, new object: {same_id_copy == cnc and same_id_copy is not cnc}")
print(f"  Different machine  : {plant['CNC-02'] == cnc}")

state_path = os.path.join("plant_data", "plant_state.json")
plant.save(state_path)
loaded = Plant.load(state_path)
print(f"\nSaved to {state_path}")
print(f"Loaded back      : {loaded.name} with {len(loaded)} machines")
print(f"CNC-01 survived? : {loaded['CNC-01'] == cnc} | readings: {loaded['CNC-01'].readings}")
