from models.flight import Flight
from models.flight_schedule import FlightSchedule
from models.booking import Booking
from utils.file_handler import FileHandler


class FlightManager:
    """Business logic layer for flights, schedules, bookings, search, sort, save, and load."""

    def __init__(self):
        self.flights = []
        self.schedules = []
        self.bookings = []

    # ---------- Find helpers ----------
    def find_flight(self, flight_id: str):
        return next((f for f in self.flights if f.flight_id.lower() == flight_id.lower()), None)

    def find_schedule(self, schedule_id: str):
        return next((s for s in self.schedules if s.schedule_id.lower() == schedule_id.lower()), None)

    def find_booking(self, booking_id: str):
        return next((b for b in self.bookings if b.booking_id.lower() == booking_id.lower()), None)

    # ---------- Flight management ----------
    def add_flight(self, flight: Flight):
        if self.find_flight(flight.flight_id):
            raise ValueError('Flight ID already exists.')
        self.flights.append(flight)

    def update_flight(self, flight_id: str, airline=None, origin=None, destination=None, duration=None):
        flight = self.find_flight(flight_id)
        if not flight:
            raise ValueError('Flight not found.')
        if airline: flight.airline = airline
        if origin: flight.origin = origin
        if destination: flight.destination = destination
        if duration: flight.duration = duration

    def delete_flight(self, flight_id: str):
        if any(s.flight_id.lower() == flight_id.lower() for s in self.schedules):
            raise ValueError('Cannot delete flight because it has schedules.')
        flight = self.find_flight(flight_id)
        if not flight:
            raise ValueError('Flight not found.')
        self.flights.remove(flight)

    # ---------- Schedule management ----------
    def add_schedule(self, schedule: FlightSchedule):
        if self.find_schedule(schedule.schedule_id):
            raise ValueError('Schedule ID already exists.')
        if not self.find_flight(schedule.flight_id):
            raise ValueError('Flight ID does not exist.')
        self.schedules.append(schedule)

    def update_schedule(self, schedule_id: str, departure_date=None, departure_time=None, ticket_price=None, available_seats=None):
        schedule = self.find_schedule(schedule_id)
        if not schedule:
            raise ValueError('Schedule not found.')
        if departure_date: schedule.departure_date = departure_date
        if departure_time: schedule.departure_time = departure_time
        if ticket_price is not None: schedule.ticket_price = float(ticket_price)
        if available_seats is not None: schedule.available_seats = int(available_seats)

    def delete_schedule(self, schedule_id: str):
        if any(b.schedule_id.lower() == schedule_id.lower() for b in self.bookings):
            raise ValueError('Cannot delete schedule because it has bookings.')
        schedule = self.find_schedule(schedule_id)
        if not schedule:
            raise ValueError('Schedule not found.')
        self.schedules.remove(schedule)

    # ---------- Booking management ----------
    def create_booking(self, booking_id: str, schedule_id: str, customer_name: str, number_of_tickets: int, booking_date: str):
        if self.find_booking(booking_id):
            raise ValueError('Booking ID already exists.')
        schedule = self.find_schedule(schedule_id)
        if not schedule:
            raise ValueError('Schedule not found.')
        if number_of_tickets <= 0:
            raise ValueError('Number of tickets must be greater than 0.')
        if schedule.available_seats < number_of_tickets:
            raise ValueError('Not enough available seats.')
        booking = Booking(booking_id, schedule_id, customer_name, number_of_tickets, booking_date, schedule.ticket_price)
        self.bookings.append(booking)
        schedule.available_seats -= number_of_tickets
        return booking

    def modify_booking(self, booking_id: str, new_number_of_tickets: int):
        booking = self.find_booking(booking_id)
        if not booking:
            raise ValueError('Booking not found.')
        schedule = self.find_schedule(booking.schedule_id)
        if not schedule:
            raise ValueError('Related schedule not found.')
        if new_number_of_tickets <= 0:
            raise ValueError('Number of tickets must be greater than 0.')
        difference = new_number_of_tickets - booking.number_of_tickets
        if difference > schedule.available_seats:
            raise ValueError('Not enough available seats for this update.')
        schedule.available_seats -= difference
        booking.number_of_tickets = new_number_of_tickets

    def cancel_booking(self, booking_id: str):
        booking = self.find_booking(booking_id)
        if not booking:
            raise ValueError('Booking not found.')
        schedule = self.find_schedule(booking.schedule_id)
        if schedule:
            schedule.available_seats += booking.number_of_tickets
        self.bookings.remove(booking)

    # ---------- Search ----------
    def search(self, keyword: str):
        key = keyword.lower().strip()
        matched_flights = [f for f in self.flights if key in f.airline.lower() or key in f.origin.lower() or key in f.destination.lower()]
        matched_schedules = [s for s in self.schedules if key in s.departure_date.lower() or key in s.departure_time.lower() or key in s.flight_id.lower()]
        return matched_flights, matched_schedules

    # ---------- Sorting ----------
    @staticmethod
    def _duration_to_minutes(duration: str):
        hours, minutes = duration.split(':')
        return int(hours) * 60 + int(minutes)

    def sort_schedules_by_price(self):
        return sorted(self.schedules, key=lambda s: s.ticket_price)

    def sort_schedules_by_available_seats(self):
        return sorted(self.schedules, key=lambda s: s.available_seats, reverse=True)

    def sort_schedules_by_departure_date(self):
        return sorted(self.schedules, key=lambda s: (s.departure_date, s.departure_time))

    def sort_flights_by_duration(self):
        return sorted(self.flights, key=lambda f: self._duration_to_minutes(f.duration))

    # ---------- File I/O ----------
    def save_data(self, data_folder='data'):
        FileHandler.write_lines(f'{data_folder}/flights.txt', [f.to_line() for f in self.flights])
        FileHandler.write_lines(f'{data_folder}/schedules.txt', [s.to_line() for s in self.schedules])
        FileHandler.write_lines(f'{data_folder}/bookings.txt', [b.to_line() for b in self.bookings])

    def load_data(self, data_folder='data'):
        self.flights = [Flight.from_line(line) for line in FileHandler.read_lines(f'{data_folder}/flights.txt')]
        self.schedules = [FlightSchedule.from_line(line) for line in FileHandler.read_lines(f'{data_folder}/schedules.txt')]
        self.bookings = [Booking.from_line(line) for line in FileHandler.read_lines(f'{data_folder}/bookings.txt')]
