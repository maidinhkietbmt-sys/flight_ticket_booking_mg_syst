# Flight Ticket Booking Management System

Subject: PFP191 - Programming Fundamentals with Python  
Topic: Flight Ticket Booking Management System

## Main features

- Manage flight information: add, update, delete, display.
- Manage flight schedules with date, time, ticket price, and available seats.
- Create, modify, cancel, and view ticket bookings.
- Automatically reduce available seats when booking is created.
- Automatically restore available seats when booking is cancelled.
- Search by airline, origin, destination, departure date, departure time, or flight ID.
- Sort by ticket price, flight duration, available seats, and departure date.
- Save and load data from text files.
- Modular Python structure with OOP, exception handling, and file I/O.

## How to run

```bash
python main.py
```

Run the command inside the `Flight_Ticket_Booking_Management_System` folder.

## Folder structure

```text
models/      Model classes: Flight, FlightSchedule, Booking
services/    FlightManager business logic
utils/       File handling and input validation helpers
data/        Text files for flights, schedules, and bookings
docs/        Technical report
slides/      Presentation slides
main.py      Console menu application
```
