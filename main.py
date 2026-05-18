from services.flight_manager import FlightManager
from models.flight import Flight
from models.flight_schedule import FlightSchedule
from utils.validators import input_non_empty, input_int, input_float, input_date, input_time

manager = FlightManager()


def print_items(title, items):
    print('\n' + title)
    print('-' * 90)
    if not items:
        print('No data found.')
    else:
        for item in items:
            print(item)
    print('-' * 90)


def manage_flights():
    while True:
        print('\n--- Flight Management ---')
        print('1. Add Flight')
        print('2. Update Flight')
        print('3. Delete Flight')
        print('4. Display Flights')
        print('0. Back')
        choice = input('Choose an option: ')
        try:
            if choice == '1':
                flight = Flight(
                    input_non_empty('Flight ID: '),
                    input_non_empty('Airline: '),
                    input_non_empty('Origin: '),
                    input_non_empty('Destination: '),
                    input_time('Duration (HH:MM): ')
                )
                manager.add_flight(flight)
                print('Flight added successfully.')
            elif choice == '2':
                flight_id = input_non_empty('Flight ID to update: ')
                print('Leave blank to keep old value.')
                airline = input('New airline: ').strip() or None
                origin = input('New origin: ').strip() or None
                destination = input('New destination: ').strip() or None
                duration = input('New duration (HH:MM): ').strip() or None
                manager.update_flight(flight_id, airline, origin, destination, duration)
                print('Flight updated successfully.')
            elif choice == '3':
                manager.delete_flight(input_non_empty('Flight ID to delete: '))
                print('Flight deleted successfully.')
            elif choice == '4':
                print_items('Flight List', manager.flights)
            elif choice == '0':
                return
            else:
                print('Invalid option.')
        except Exception as e:
            print('Error:', e)


def manage_schedules():
    while True:
        print('\n--- Flight Schedule Management ---')
        print('1. Add Schedule')
        print('2. Update Schedule')
        print('3. Delete Schedule')
        print('4. Display Schedules')
        print('0. Back')
        choice = input('Choose an option: ')
        try:
            if choice == '1':
                schedule = FlightSchedule(
                    input_non_empty('Schedule ID: '),
                    input_non_empty('Flight ID: '),
                    input_date('Departure date (YYYY-MM-DD): '),
                    input_time('Departure time (HH:MM): '),
                    input_float('Ticket price: ', 0),
                    input_int('Available seats: ', 0)
                )
                manager.add_schedule(schedule)
                print('Schedule added successfully.')
            elif choice == '2':
                schedule_id = input_non_empty('Schedule ID to update: ')
                print('Leave blank to keep old value.')
                departure_date = input('New departure date (YYYY-MM-DD): ').strip() or None
                departure_time = input('New departure time (HH:MM): ').strip() or None
                price_text = input('New ticket price: ').strip()
                seats_text = input('New available seats: ').strip()
                manager.update_schedule(schedule_id, departure_date, departure_time,
                                        float(price_text) if price_text else None,
                                        int(seats_text) if seats_text else None)
                print('Schedule updated successfully.')
            elif choice == '3':
                manager.delete_schedule(input_non_empty('Schedule ID to delete: '))
                print('Schedule deleted successfully.')
            elif choice == '4':
                print_items('Schedule List', manager.schedules)
            elif choice == '0':
                return
            else:
                print('Invalid option.')
        except Exception as e:
            print('Error:', e)


def manage_bookings():
    while True:
        print('\n--- Booking Management ---')
        print('1. Create Booking')
        print('2. Modify Booking')
        print('3. Cancel Booking')
        print('4. View Bookings')
        print('0. Back')
        choice = input('Choose an option: ')
        try:
            if choice == '1':
                booking = manager.create_booking(
                    input_non_empty('Booking ID: '),
                    input_non_empty('Schedule ID: '),
                    input_non_empty('Customer name: '),
                    input_int('Number of tickets: ', 1),
                    input_date('Booking date (YYYY-MM-DD): ')
                )
                print('Booking created successfully.')
                print(booking)
            elif choice == '2':
                manager.modify_booking(input_non_empty('Booking ID to modify: '), input_int('New number of tickets: ', 1))
                print('Booking updated successfully.')
            elif choice == '3':
                manager.cancel_booking(input_non_empty('Booking ID to cancel: '))
                print('Booking cancelled successfully.')
            elif choice == '4':
                print_items('Booking List', manager.bookings)
            elif choice == '0':
                return
            else:
                print('Invalid option.')
        except Exception as e:
            print('Error:', e)


def search_data():
    keyword = input_non_empty('Enter airline, origin, destination, date, time, or flight ID to search: ')
    flights, schedules = manager.search(keyword)
    print_items('Matched Flights', flights)
    print_items('Matched Schedules', schedules)


def sort_data():
    print('\n--- Sort Menu ---')
    print('1. Sort schedules by ticket price')
    print('2. Sort flights by duration')
    print('3. Sort schedules by available seats')
    print('4. Sort schedules by departure date')
    choice = input('Choose an option: ')
    if choice == '1':
        print_items('Schedules Sorted by Ticket Price', manager.sort_schedules_by_price())
    elif choice == '2':
        print_items('Flights Sorted by Duration', manager.sort_flights_by_duration())
    elif choice == '3':
        print_items('Schedules Sorted by Available Seats', manager.sort_schedules_by_available_seats())
    elif choice == '4':
        print_items('Schedules Sorted by Departure Date', manager.sort_schedules_by_departure_date())
    else:
        print('Invalid option.')


def main():
    try:
        manager.load_data('data')
        print('Sample data loaded successfully.')
    except Exception as e:
        print('Could not load data:', e)

    while True:
        print('\n===== FLIGHT TICKET BOOKING MANAGEMENT SYSTEM =====')
        print('1. Manage Flights')
        print('2. Manage Flight Schedules')
        print('3. Manage Bookings')
        print('4. Search Flights / Schedules')
        print('5. Sort Flights / Schedules')
        print('6. Save Data')
        print('7. Load Data')
        print('0. Exit')
        choice = input('Choose an option: ')
        try:
            if choice == '1':
                manage_flights()
            elif choice == '2':
                manage_schedules()
            elif choice == '3':
                manage_bookings()
            elif choice == '4':
                search_data()
            elif choice == '5':
                sort_data()
            elif choice == '6':
                manager.save_data('data')
                print('Data saved successfully.')
            elif choice == '7':
                manager.load_data('data')
                print('Data loaded successfully.')
            elif choice == '0':
                manager.save_data('data')
                print('Goodbye! Data saved.')
                break
            else:
                print('Invalid option. Please try again.')
        except Exception as e:
            print('Error:', e)


if __name__ == '__main__':
    main()
