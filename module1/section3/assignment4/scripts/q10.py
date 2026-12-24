# Name: Sourav | Question 10 - Cartons, distance and delivery fee

import math


def boxes_needed(total_tiffins, per_box=6):
    """Return the whole number of cartons needed to pack all tiffins."""
    return math.ceil(total_tiffins / per_box)


def road_distance_km(lat1, lon1, lat2, lon2, road_factor=1.3):
    """Estimate road distance in km between two coordinates using haversine formula."""
    radius_km = 6371
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    straight_km = 2 * radius_km * math.asin(math.sqrt(a))
    return round(straight_km * road_factor, 2)


def delivery_fee(distance_km, free_upto=3, per_km=8):
    """Calculate delivery fee: free within free_upto km, per_km for each completed extra km."""
    if distance_km <= free_upto:
        return 0
    return math.floor(distance_km - free_upto) * per_km


# Cartons: check the function with 47 tiffins and with 48.
print(f"Tiffins today: 47 -> cartons required: {boxes_needed(47)}")
print(f"Tiffins today: 48 -> cartons required: {boxes_needed(48)}\n")

KITCHEN = (28.5494, 77.2001)  # Hauz Khas
DROPS = {
    "Green Park": (28.5601, 77.2065),
    "Saket": (28.5245, 77.2066),
    "Connaught Pl": (28.6315, 77.2167),
    "Dwarka S-12": (28.5921, 77.0460),
}

print(f"{'DROP POINT':<15}{'KM':>7}{'FEE':>7}")
print("-" * 29)
distances = []
for area, (lat, lon) in DROPS.items():
    dist = road_distance_km(KITCHEN[0], KITCHEN[1], lat, lon)
    distances.append(dist)
    fee = delivery_fee(dist)
    print(f"{area:<15}{dist:>7.2f}{fee:>7}")

print(f"\nFarthest drop is within a 25 km radius: {all(d <= 25 for d in distances)}")
