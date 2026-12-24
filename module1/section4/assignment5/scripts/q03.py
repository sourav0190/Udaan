# Name: Prachi | Question 3 - The shift readings


def moving_average(values, window=3):
    """Return the moving average over each consecutive window of readings."""
    return [
        round(sum(values[i : i + window]) / window, 2)
        for i in range(len(values) - window + 1)
    ]


readings = [68.4, 70.1, 69.8, 74.2, 81.7, 79.9, 72.5, 68.0]

print(f"Readings taken  : {readings}")
print(f"Count           : {len(readings)}")
print(f"First / last    : {readings[0]} / {readings[-1]}")
print(f"First three     : {readings[:3]}")
print(f"Last three      : {readings[-3:]}")
print(f"Every second one: {readings[::2]}")
print(f"Reversed        : {readings[::-1]}")

readings.append(66.3)
readings.insert(0, 65.0)
print(f"\nAfter append and insert: {readings}")

readings.remove(81.7)
popped = readings.pop()
print(f"Removed the bad spike, popped {popped}")
print(f"Now                    : {readings}")

print(f"\nHighest           : {max(readings)}")
print(f"Lowest            : {min(readings)}")
print(f"Average           : {round(sum(readings) / len(readings), 2)}")
print(f"Sorted copy       : {sorted(readings)}")
print(f"Original untouched: {readings}")

above_72 = [temp for temp in readings if temp > 72]
fahrenheit = [round(temp * 9 / 5 + 32, 1) for temp in readings]

print(f"\nAbove 72 C       : {above_72}")
print(f"In Fahrenheit    : {fahrenheit}")
print(f"3 point smoothing: {moving_average(readings)}")
