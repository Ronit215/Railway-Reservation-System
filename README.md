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
| Child    | 5 - 11    | 0.50       |
| Adult    | 12 - 59   | 1.00       |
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

## Sample Run

```
----- BOOKING DETAILS -----
Booking No : PNR1001
Passenger  : Riya (Age 65, Senior)
Train      : 12301 Howrah Rajdhani
Route      : Howrah -> Delhi
Date       : 10-12-2026
Fare       : Rs 1305.0
Seats left : 4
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

> Name : Dibyendu Paul 
       Ronit Bouri
       Sushant |
> Department : CSE |
> Semester : 3rd |
> Course: CS393 – Python Programming
