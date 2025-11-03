# ticket_booking.py

def available_seats(total_seats, booked_seats):
    """Return list of available seat numbers."""
    return [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]


def book_seat(booked, seat, total):
    """Book a seat if available."""
    if seat in booked:
        print(f"Seat {seat} is already booked.")
    elif seat < 1 or seat > total:
        print("Invalid seat number.")
    else:
        booked.append(seat)
    return booked


def cancel_seat(booked, seat):
    """Cancel a booked seat if it exists."""
    if seat in booked:
        booked.remove(seat)
    else:
        print(f"Seat {seat} was not booked.")
    return booked


# Example
if __name__ == "__main__":
    total_seats = 10
    booked = [2, 5, 7]

    booked = book_seat(booked, 3, total_seats)
    booked = cancel_seat(booked, 5)

    print("Available seats:", available_seats(total_seats, booked))
