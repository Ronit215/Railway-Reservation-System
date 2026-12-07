
# ==========================================================
# PROJECT: RAILWAY TICKET FARE AND RESERVATION CALCULATOR
# LANGUAGE: PYTHON
# INTERFACE: CONSOLE
# STORAGE: TEMPORARY (LISTS AND DICTIONARIES)
# ==========================================================

# ---------------- TRAIN DATA ----------------

trains = [
    {
        "number": 1001,
        "name": "Bengal Express",
        "source": "Kolkata",
        "destination": "Delhi",
        "distance": 1450,
        "seats": 5
    },
    {
        "number": 1002,
        "name": "Eastern Express",
        "source": "Kolkata",
        "destination": "Mumbai",
        "distance": 1950,
        "seats": 8
    },
    {
        "number": 1003,
        "name": "City Express",
        "source": "Delhi",
        "destination": "Kolkata",
        "distance": 1450,
        "seats": 6
    },
    {
        "number": 1004,
        "name": "Durgapur Express",
        "source": "Kolkata",
        "destination": "Durgapur",
        "distance": 180,
        "seats": 10
    }
]

# ---------------- BOOKING DATA ----------------

bookings = []

booking_counter = 1001

# Sample educational fare rate (not official railway fares)
RATE_PER_KM = 0.80


# ---------------- INPUT VALIDATION ----------------

def get_integer(message):
    while True:
        try:
            value = int(input(message))

            if value < 0:
                print("Please enter a positive number.")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a number.")


def find_train(train_number):
    for train in trains:
        if train["number"] == train_number:
            return train

    return None


# ---------------- DISPLAY TRAINS ----------------

def display_trains():
    print("\n============== AVAILABLE TRAINS ==============")

    for train in trains:
        print("----------------------------------------------")
        print("Train Number :", train["number"])
        print("Train Name   :", train["name"])
        print("Source       :", train["source"])
        print("Destination  :", train["destination"])
        print("Distance     :", train["distance"], "KM")
        print("Available Seats:", train["seats"])

    print("----------------------------------------------")


# ---------------- SEARCH TRAIN ----------------

def search_train():
    print("\n============== SEARCH TRAIN ==============")

    source = input("Enter source station: ").strip()
    destination = input("Enter destination station: ").strip()

    found = False

    for train in trains:
        if (train["source"].lower() == source.lower()
                and train["destination"].lower() == destination.lower()):

            print("\nTrain Found!")
            print("Train Number :", train["number"])
            print("Train Name   :", train["name"])
            print("Source       :", train["source"])
            print("Destination  :", train["destination"])
            print("Distance     :", train["distance"], "KM")
            print("Available Seats:", train["seats"])

            found = True

    if not found:
        print("Sorry! No train found for this route.")


# ---------------- FARE CALCULATION ----------------

def calculate_fare(train, age):
    base_fare = train["distance"] * RATE_PER_KM

    if age < 12:
        category = "Child"
        fare = base_fare * 0.50

    elif age >= 60:
        category = "Senior Citizen"
        fare = base_fare * 0.80

    else:
        category = "Adult"
        fare = base_fare

    return round(fare, 2), category


def fare_calculator():
    print("\n============== FARE CALCULATOR ==============")

    display_trains()

    train_number = get_integer("Enter train number: ")
    train = find_train(train_number)

    if train is None:
        print("Invalid train number!")
        return

    age = get_integer("Enter passenger age: ")

    if age == 0:
        print("Age must be greater than zero.")
        return

    fare, category = calculate_fare(train, age)

    print("\n============== FARE DETAILS ==============")
    print("Train Name :", train["name"])
    print("Distance   :", train["distance"], "KM")
    print("Passenger Category:", category)
    print("Ticket Fare: Rs.", fare)
    print("===========================================")


# ---------------- SEAT AVAILABILITY ----------------

def check_seat_availability():
    print("\n============== SEAT AVAILABILITY ==============")

    display_trains()

    train_number = get_integer("Enter train number: ")
    train = find_train(train_number)

    if train is None:
        print("Train not found!")
        return

    print("\nTrain Name:", train["name"])
    print("Available Seats:", train["seats"])

    if train["seats"] > 0:
        print("Status: Seats Available")
    else:
        print("Status: No Seats Available")


# ---------------- BOOK TICKET ----------------

def book_ticket():
    global booking_counter

    print("\n============== TICKET BOOKING ==============")

    display_trains()

    train_number = get_integer("Enter train number: ")
    train = find_train(train_number)

    if train is None:
        print("Invalid train number!")
        return

    if train["seats"] <= 0:
        print("Sorry! No seats available.")
        return

    print("\nEnter Passenger Details")

    name = input("Passenger Name: ").strip()

    if not name:
        print("Passenger name cannot be empty.")
        return

    age = get_integer("Passenger Age: ")

    if age == 0 or age > 120:
        print("Please enter a valid age between 1 and 120.")
        return

    fare, category = calculate_fare(train, age)

    print("\n============== BOOKING SUMMARY ==============")
    print("Passenger Name:", name)
    print("Passenger Age:", age)
    print("Passenger Category:", category)
    print("Train Name:", train["name"])
    print("From:", train["source"])
    print("To:", train["destination"])
    print("Distance:", train["distance"], "KM")
    print("Ticket Fare: Rs.", fare)

    confirm = input("\nConfirm Booking? (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Booking Cancelled by User.")
        return

    # Generate booking ID
    booking_id = "RLY" + str(booking_counter)

    # Store booking information
    booking = {
        "booking_id": booking_id,
        "passenger_name": name,
        "age": age,
        "category": category,
        "train_number": train["number"],
        "train_name": train["name"],
        "source": train["source"],
        "destination": train["destination"],
        "distance": train["distance"],
        "fare": fare,
        "status": "Confirmed"
    }

    bookings.append(booking)

    # Reduce available seats
    train["seats"] -= 1

    booking_counter += 1

    print("\n==============================================")
    print("          TICKET BOOKED SUCCESSFULLY!")
    print("==============================================")
    print("Booking ID:", booking_id)
    print("Passenger:", name)
    print("Train:", train["name"])
    print("From:", train["source"])
    print("To:", train["destination"])
    print("Fare: Rs.", fare)
    print("Booking Status: CONFIRMED")
    print("==============================================")


# ---------------- CANCEL TICKET ----------------

def cancel_ticket():
    print("\n============== TICKET CANCELLATION ==============")

    booking_id = input("Enter Booking ID: ").strip().upper()

    for booking in bookings:

        if booking["booking_id"] == booking_id:

            if booking["status"] == "Cancelled":
                print("This ticket is already cancelled.")
                return

            booking["status"] = "Cancelled"

            # Restore available seat
            train = find_train(booking["train_number"])

            if train is not None:
                train["seats"] += 1

            print("\nTicket Cancelled Successfully!")
            print("Booking ID:", booking_id)
            print("Passenger:", booking["passenger_name"])
            print("Status: CANCELLED")

            return

    print("Booking ID not found!")


# ---------------- VIEW BOOKING DETAILS ----------------

def view_booking_details():
    print("\n============== BOOKING DETAILS ==============")

    booking_id = input(
        "Enter Booking ID (or press Enter for all bookings): "
    ).strip().upper()

    found = False

    for booking in bookings:

        if booking_id == "" or booking["booking_id"] == booking_id:

            print("\n----------------------------------------------")
            print("Booking ID:", booking["booking_id"])
            print("Passenger Name:", booking["passenger_name"])
            print("Age:", booking["age"])
            print("Category:", booking["category"])
            print("Train Number:", booking["train_number"])
            print("Train Name:", booking["train_name"])
            print("Source:", booking["source"])
            print("Destination:", booking["destination"])
            print("Distance:", booking["distance"], "KM")
            print("Fare: Rs.", booking["fare"])
            print("Status:", booking["status"])

            found = True

    if not found:
        print("No booking details found.")


# ---------------- MAIN MENU ----------------

def main():

    while True:

        print("\n")
        print("=" * 55)
        print("       INDIAN RAILWAY RESERVATION SYSTEM")
        print("=" * 55)

        print("1. Display All Trains")
        print("2. Search Train")
        print("3. Check Seat Availability")
        print("4. Calculate Ticket Fare")
        print("5. Book Ticket")
        print("6. Cancel Ticket")
        print("7. View Booking Details")
        print("8. Exit")

        print("=" * 55)

        choice = input("Enter Your Choice (1-8): ").strip()

        if choice == "1":
            display_trains()

        elif choice == "2":
            search_train()

        elif choice == "3":
            check_seat_availability()

        elif choice == "4":
            fare_calculator()

        elif choice == "5":
            book_ticket()

        elif choice == "6":
            cancel_ticket()

        elif choice == "7":
            view_booking_details()

        elif choice == "8":
            print("\nThank you for using Railway Reservation System!")
            print("Program Closed Successfully.")
            break

        else:
            print("Invalid Choice! Please select between 1 and 8.")


# ---------------- START PROGRAM ----------------

if __name__ == "__main__":
    main()
