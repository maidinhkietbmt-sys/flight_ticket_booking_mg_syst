
from services.flight_manager import FlightManager
from models.flight import Flight
from models.flight_schedule import FlightSchedule

def run_test():
    m = FlightManager()
    m.add_flight(Flight("F100", "Test Air", "A", "B", "01:00"))
    m.add_schedule(FlightSchedule("S100", "F100", "2026-06-01", "10:00", 100.0, 10))
    b = m.create_booking("B100", "S100", "Test Customer", 2, "2026-05-18")
    assert b.total_amount == 200.0
    assert m.find_schedule("S100").available_seats == 8
    m.cancel_booking("B100")
    assert m.find_schedule("S100").available_seats == 10
    print("All tests passed.")

if __name__ == "__main__":
    run_test()
