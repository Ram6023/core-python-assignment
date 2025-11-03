# taxi_fare.py

def calculate_fare(distance):
    """Calculate fare for a single trip."""
    base_fare = 50
    distance_rate = 10
    total = base_fare + (distance_rate * distance)
    return total


# Example
if __name__ == "__main__":
    trips = [5, 10, 3]
    total_fare = 0

    for i, dist in enumerate(trips, start=1):
        fare = calculate_fare(dist)
        print(f"Trip {i}: ${fare}")
        total_fare += fare

    print(f"Total Fare: ${total_fare}")
