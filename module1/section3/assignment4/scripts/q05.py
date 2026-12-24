# Name: Sourav | Question 5 - Packing today's orders into rider trips

ORDERS = [
    {"id": "A101", "prep": 12, "status": "confirmed"},
    {"id": "A102", "prep": 20, "status": "cancelled"},
    {"id": "A103", "prep": 18, "status": "confirmed"},
    {"id": "A104", "prep": 9, "status": "confirmed"},
    {"id": "A105", "prep": 25, "status": "confirmed"},
    {"id": "A106", "prep": 7, "status": "cancelled"},
    {"id": "A107", "prep": 14, "status": "confirmed"},
    {"id": "A108", "prep": 11, "status": "confirmed"},
    {"id": "A109", "prep": 16, "status": "confirmed"},
]

SLOT_CAPACITY = 30  # minutes of kitchen time per rider trip
MAX_TRIPS = 3

trips = []
current_trip = []
current_time = 0
i = 0

while i < len(ORDERS):
    order = ORDERS[i]
    if order["status"] == "cancelled":
        i += 1
        continue

    if current_time + order["prep"] > SLOT_CAPACITY and current_trip:
        trips.append((current_trip, current_time))
        if len(trips) == MAX_TRIPS:
            break
        current_trip = []
        current_time = 0

    current_trip.append(order["id"])
    current_time += order["prep"]
    i += 1

if current_trip and len(trips) < MAX_TRIPS:
    trips.append((current_trip, current_time))

leftover = []
while i < len(ORDERS):
    if ORDERS[i]["status"] == "confirmed":
        leftover.append(ORDERS[i]["id"])
    i += 1

trip_num = 0
while trip_num < len(trips):
    order_ids, kitchen_time = trips[trip_num]
    ids_text = ", ".join(order_ids)
    print(f"Trip {trip_num + 1}: {ids_text:<20}kitchen time = {kitchen_time} min")
    trip_num += 1

print(f"\nPushed to the next batch: {', '.join(leftover)}")
