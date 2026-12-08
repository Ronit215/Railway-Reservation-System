"""
Project 8: Railway Ticket Fare and Reservation Calculator
CS393 - Python Programming
Menu-driven program; all data lives in memory for one session.
"""

# ---------------------------------------------------------------
# STEP 1: DATA  (trains, rates, categories)
# ---------------------------------------------------------------
SEAT_CAPACITY = 5          # fixed seat capacity per train (Req 74)
RATE_PER_KM = 1.5          # base fare in Rs per km

# train_no: [name, source, destination, distance_km, seats_available]
trains = {
    12301: ["Howrah Rajdhani", "Howrah", "Delhi", 1450, SEAT_CAPACITY],
    12841: ["Coromandel Express", "Howrah", "Chennai", 1660, SEAT_CAPACITY],
    12859: ["Gitanjali Express", "Howrah", "Mumbai", 1960, SEAT_CAPACITY],
    12019: ["Shatabdi Express", "Howrah", "Ranchi", 410, SEAT_CAPACITY],
    12302: ["Delhi Rajdhani", "Delhi", "Howrah", 1450, SEAT_CAPACITY],
}

# category: fare multiplier
CATEGORIES = {
    "adult": 1.00,
    "child": 0.50,      # age 5-11 pays half
    "senior": 0.60,     # age 60+ gets 40% concession
}

bookings = {}              # booking_no: dict of booking details
booking_counter = 1000     # used to generate booking numbers


# ---------------------------------------------------------------
# STEP 2: HELPER FUNCTIONS
# ---------------------------------------------------------------
def get_category(age):
    """Decide passenger category from age."""
    if age < 5:
        return "infant"
    if age < 12:
        return "child"
    if age >= 60:
        return "senior"
    return "adult"


def calculate_fare(distance, category):
    """Fare = distance * rate * category multiplier. Infants travel free."""
    if category == "infant":
        return 0.0
    return round(distance * RATE_PER_KM * CATEGORIES[category], 2)


def generate_booking_number():
    """Simple booking number like PNR1001."""
    global booking_counter
    booking_counter += 1
    return f"PNR{booking_counter}"


def read_int(prompt, low=None, high=None):
    """Keep asking until the user enters a valid integer."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  Please enter a number.")
            continue
        if (low is not None and value < low) or (high is not None and value > high):
            print(f"  Enter a value between {low} and {high}.")
            continue
        return value


# ---------------------------------------------------------------
# STEP 3: FEATURES (one function per requirement)
# ---------------------------------------------------------------
def display_trains(source=None, destination=None):
    """Req 71, 72: list all trains or filter by source and destination."""
    print(f"\n{'No.':<7}{'Name':<22}{'From':<10}{'To':<10}{'Km':<7}{'Seats'}")
    print("-" * 62)
    found = False
    for no, (name, src, dst, km, seats) in trains.items():
        if source and src.lower() != source.lower():
            continue
        if destination and dst.lower() != destination.lower():
            continue
        print(f"{no:<7}{name:<22}{src:<10}{dst:<10}{km:<7}{seats}")
        found = True
    if not found:
        print("No trains found for this route.")
    return found


def search_trains():
    source = input("Source: ").strip()
    destination = input("Destination: ").strip()
    display_trains(source, destination)


def book_ticket():
    """Req 73, 75, 76, 77, 79."""
    display_trains()
    train_no = read_int("\nEnter train number: ")
    if train_no not in trains:
        print("Invalid train number.")
        return

    name, src, dst, km, seats = trains[train_no]
    if seats == 0:
        print("Sorry, no seats available on this train.")
        return

    p_name = input("Passenger name: ").strip()
    if not p_name:
        print("Name cannot be empty.")
        return
    age = read_int("Age: ", 0, 120)
    date = input("Journey date (DD-MM-YYYY): ").strip()

    category = get_category(age)
    fare = calculate_fare(km, category)

    print(f"\nCategory: {category.title()} | Fare: Rs {fare}")
    if input("Confirm booking? (y/n): ").lower() != "y":
        print("Booking not confirmed.")
        return

    booking_no = generate_booking_number()
    bookings[booking_no] = {
        "name": p_name, "age": age, "category": category,
        "train_no": train_no, "train_name": name,
        "source": src, "destination": dst,
        "date": date, "fare": fare,
    }
    trains[train_no][4] -= 1   # update seat count (Req 79)
    print(f"\nBooking CONFIRMED. Booking number: {booking_no}")
    print(f"Remaining seats on {name}: {trains[train_no][4]}")


def cancel_ticket():
    """Req 78, 79."""
    booking_no = input("Enter booking number: ").strip().upper()
    if booking_no not in bookings:
        print("Booking not found.")
        return
    b = bookings.pop(booking_no)
    trains[b["train_no"]][4] += 1   # give the seat back
    print(f"Booking {booking_no} cancelled. Refund: Rs {b['fare']}")
    print(f"Seats now available on {b['train_name']}: {trains[b['train_no']][4]}")


def show_booking():
    """Req 80: show one booking's details and remaining seats."""
    booking_no = input("Enter booking number: ").strip().upper()
    if booking_no not in bookings:
        print("Booking not found.")
        return
    b = bookings[booking_no]
    print("\n----- BOOKING DETAILS -----")
    print(f"Booking No : {booking_no}")
    print(f"Passenger  : {b['name']} (Age {b['age']}, {b['category'].title()})")
    print(f"Train      : {b['train_no']} {b['train_name']}")
    print(f"Route      : {b['source']} -> {b['destination']}")
    print(f"Date       : {b['date']}")
    print(f"Fare       : Rs {b['fare']}")
    print(f"Seats left : {trains[b['train_no']][4]}")


def show_all_bookings():
    if not bookings:
        print("No bookings yet.")
        return
    print(f"\n{'Booking':<10}{'Passenger':<16}{'Train':<8}{'Date':<12}{'Fare'}")
    print("-" * 52)
    for no, b in bookings.items():
        print(f"{no:<10}{b['name']:<16}{b['train_no']:<8}{b['date']:<12}{b['fare']}")


# ---------------------------------------------------------------
# STEP 4: MENU LOOP
# ---------------------------------------------------------------
def main():
    menu = """
===== RAILWAY RESERVATION SYSTEM =====
1. Display all trains
2. Search trains (source -> destination)
3. Book ticket
4. Cancel ticket
5. View booking details
6. View all bookings
7. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        if choice == "1":
            display_trains()
        elif choice == "2":
            search_trains()
        elif choice == "3":
            book_ticket()
        elif choice == "4":
            cancel_ticket()
        elif choice == "5":
            show_booking()
        elif choice == "6":
            show_all_bookings()
        elif choice == "7":
            print("Thank you. Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
