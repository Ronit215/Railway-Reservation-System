# Railway Ticket Fare and Reservation Calculator

A menu-driven Python program that manages train bookings: it lists trains, checks seat availability, calculates fares by distance and passenger category, generates booking numbers, and handles cancellations.

Built for **CS393 – Python Programming** (Project 8).

---

## Features

- Maintain a list of trains (number, name, source, destination, distance)
- Search trains by source and destination
- Accept passenger name, age and journey date
- Fixed seat capacity per train, checked before every booking
- Fare calculated from distance and passenger category
- Auto-generated booking numbers (e.g. `PNR1001`)
- Cancel a confirmed booking and release the seat
- Live seat count updated after every booking or cancellation
- View a single booking or all bookings in the session
- Input validation (invalid train, bad age, empty name, unknown booking number)

## Fare Rules

```
Fare = distance (km) x rate per km (Rs 1.5) x category multiplier
```

| Category | Age       | Multiplier |
|----------|-----------|------------|
| Infant   | Under 5   | Free       |
| Child    | 5 - 17   | 0.50       |
| Adult    | 18 - 59   | 1.00       |
| Senior   | 60 and up | 0.60       |

Example: a senior travelling Howrah to Delhi (1450 km) pays 1450 x 1.5 x 0.60 = **Rs 1305**.

## Requirements

- Python 3.8 or higher
- No external libraries needed

## How to Run

```bash
git clone https://github.com/<your-username>/railway-reservation-system.git
cd railway-reservation-system
python railway_reservation.py
```

On some systems use `python3` instead of `python`.

## Menu

```
===== RAILWAY RESERVATION SYSTEM =====
1. Display all trains
2. Search trains (source -> destination)
3. Book ticket
4. Cancel ticket
5. View booking details
6. View all bookings
7. Exit
```

## Sample Output

Every block below is real output from the program.

### 1. Main menu (with an invalid choice, then exit)

```text
===== RAILWAY RESERVATION SYSTEM =====
1. Display all trains
2. Search trains (source -> destination)
3. Book ticket
4. Cancel ticket
5. View booking details
6. View all bookings
7. Exit

Choose an option: 9
Invalid choice, try again.

===== RAILWAY RESERVATION SYSTEM =====
1. Display all trains
2. Search trains (source -> destination)
3. Book ticket
4. Cancel ticket
5. View booking details
6. View all bookings
7. Exit

Choose an option: 7
Thank you. Goodbye!
```

### 2. Display all trains

```text
No.    Name                  From      To        Km     Seats
--------------------------------------------------------------
12301  Howrah Rajdhani       Howrah    Delhi     1450   5
12841  Coromandel Express    Howrah    Chennai   1660   5
12859  Gitanjali Express     Howrah    Mumbai    1960   5
12019  Shatabdi Express      Howrah    Ranchi    410    5
12302  Delhi Rajdhani        Delhi     Howrah    1450   5
```

### 3. Search trains

Route found:

```text
Source: Howrah
Destination: Delhi

No.    Name                  From      To        Km     Seats
--------------------------------------------------------------
12301  Howrah Rajdhani       Howrah    Delhi     1450   5
```

No train on the route:

```text
Source: Howrah
Destination: Goa

No.    Name                  From      To        Km     Seats
--------------------------------------------------------------
No trains found for this route.
```

### 4. Fare by passenger category

The same train (Howrah to Delhi), four different passengers:

```text
Howrah -> Delhi (1450 km), rate Rs 1.5/km
--------------------------------------------
Age 3   Infant   Fare: Rs 0.0
Age 8   Child    Fare: Rs 1087.5
Age 30  Adult    Fare: Rs 2175.0
Age 65  Senior   Fare: Rs 1305.0
```

### 5. Book a ticket

**Infant (free)**

```text
(train list is shown first)

Enter train number: 12301
Passenger name: Baby Arjun
Age: 3
Journey date (DD-MM-YYYY): 10-12-2026

Category: Infant | Fare: Rs 0.0
Confirm booking? (y/n): y

Booking CONFIRMED. Booking number: PNR1001
Remaining seats on Howrah Rajdhani: 4
```

**Child (half fare)**

```text
(train list is shown first)

Enter train number: 12301
Passenger name: Meera
Age: 8
Journey date (DD-MM-YYYY): 10-12-2026

Category: Child | Fare: Rs 1087.5
Confirm booking? (y/n): y

Booking CONFIRMED. Booking number: PNR1002
Remaining seats on Howrah Rajdhani: 3
```

**Adult (full fare)**

```text
(train list is shown first)

Enter train number: 12301
Passenger name: Aman
Age: 30
Journey date (DD-MM-YYYY): 10-12-2026

Category: Adult | Fare: Rs 2175.0
Confirm booking? (y/n): y

Booking CONFIRMED. Booking number: PNR1003
Remaining seats on Howrah Rajdhani: 2
```

**Senior (concession fare)**

```text
(train list is shown first)

Enter train number: 12301
Passenger name: Riya
Age: 65
Journey date (DD-MM-YYYY): 10-12-2026

Category: Senior | Fare: Rs 1305.0
Confirm booking? (y/n): y

Booking CONFIRMED. Booking number: PNR1004
Remaining seats on Howrah Rajdhani: 1
```

Notice the seat count dropping by one after each booking and the booking numbers increasing.

**Booking not confirmed by the user**

```text
(train list is shown first)

Enter train number: 12019
Passenger name: Kabir
Age: 25
Journey date (DD-MM-YYYY): 11-12-2026

Category: Adult | Fare: Rs 615.0
Confirm booking? (y/n): n
Booking not confirmed.
```

### 6. Input validation

**Invalid train number**

```text
(train list is shown first)

Enter train number: 99999
Invalid train number.
```

**Empty passenger name**

```text
(train list is shown first)

Enter train number: 12019
Passenger name: 
Name cannot be empty.
```

**Letters entered as age**

```text
(train list is shown first)

Enter train number: 12019
Passenger name: Kabir
Age: abc
  Please enter a number.
Age: 25
Journey date (DD-MM-YYYY): 11-12-2026

Category: Adult | Fare: Rs 615.0
Confirm booking? (y/n): n
Booking not confirmed.
```

**Age out of range**

```text
(train list is shown first)

Enter train number: 12019
Passenger name: Kabir
Age: 200
  Enter a value between 0 and 120.
Age: 25
Journey date (DD-MM-YYYY): 11-12-2026

Category: Adult | Fare: Rs 615.0
Confirm booking? (y/n): n
Booking not confirmed.
```

**Train with no seats left**

```text
(train list is shown first)

Enter train number: 12859
Sorry, no seats available on this train.
```

### 7. View booking details

```text
Enter booking number: PNR1004

----- BOOKING DETAILS -----
Booking No : PNR1004
Passenger  : Riya (Age 65, Senior)
Train      : 12301 Howrah Rajdhani
Route      : Howrah -> Delhi
Date       : 10-12-2026
Fare       : Rs 1305.0
Seats left : 1
```

Booking number not found:

```text
Enter booking number: PNR9999
Booking not found.
```

### 8. View all bookings

```text
Booking   Passenger       Train   Date        Fare
----------------------------------------------------
PNR1001   Baby Arjun      12301   10-12-2026  0.0
PNR1002   Meera           12301   10-12-2026  1087.5
PNR1003   Aman            12301   10-12-2026  2175.0
PNR1004   Riya            12301   10-12-2026  1305.0
```

### 9. Cancel a ticket

```text
Enter booking number: PNR1004
Booking PNR1004 cancelled. Refund: Rs 1305.0
Seats now available on Howrah Rajdhani: 2
```

Booking number not found:

```text
Enter booking number: PNR9999
Booking not found.
```

Seat availability after the cancellation (the seat was given back):

```text
No.    Name                  From      To        Km     Seats
--------------------------------------------------------------
12301  Howrah Rajdhani       Howrah    Delhi     1450   2
```

### 10. Fare tests

```bash
python test_fare.py
```

```text
All fare tests passed.
```


## Project Structure

```
railway-reservation-system/
|-- railway_reservation.py   # main program
|-- README.md                # project documentation
|-- .gitignore               # files Git should ignore
```

## How It Works

1. **Data:** trains and bookings are stored in Python dictionaries; seats are tracked per train.
2. **Booking:** the program checks the train exists, checks seats are available, calculates the fare, asks for confirmation, generates a booking number, saves the booking and reduces the seat count.
3. **Cancellation:** the booking is removed and the seat is added back.
4. **Session-based:** data lives in memory only and resets when the program exits, as required by the project statement.

## Test Cases Covered

| Test | Expected result |
|------|-----------------|
| Search a route with no trains | "No trains found" message |
| Book more than the seat capacity | Booking refused when seats reach 0 |
| Cancel a booking | Seat count increases by 1 |
| Child, adult and senior on same train | Three different fares |
| Letters entered as age | Program asks again, does not crash |
| Unknown booking number | "Booking not found" message |

## Future Improvements

- Save bookings to a file (CSV/JSON) so they persist between runs
- Add coach classes (Sleeper, AC) with separate multipliers
- Prevent duplicate bookings for the same passenger and date
- Add a revenue summary report

## Author's

> Name : Dibyendu Paul ,
       Ronit Bouri ,
       Sushant |
> Department : CSE |
> Semester : 3rd |
> Course: CS393 – Python Programming
