class FlightSchedule:
    """Represent one scheduled departure of a flight."""

    def __init__(self, schedule_id: str, flight_id: str, departure_date: str, departure_time: str,
                 ticket_price: float, available_seats: int):
        self.schedule_id = schedule_id.strip()
        self.flight_id = flight_id.strip()
        self.departure_date = departure_date.strip()
        self.departure_time = departure_time.strip()
        self.ticket_price = float(ticket_price)
        self.available_seats = int(available_seats)

    @property
    def departure_datetime(self) -> str:
        return f"{self.departure_date} {self.departure_time}"

    def to_line(self) -> str:
        return "|".join([
            self.schedule_id, self.flight_id, self.departure_date, self.departure_time,
            str(self.ticket_price), str(self.available_seats)
        ])

    @classmethod
    def from_line(cls, line: str):
        parts = line.strip().split('|')
        if len(parts) != 6:
            raise ValueError('Invalid schedule record format')
        return cls(parts[0], parts[1], parts[2], parts[3], float(parts[4]), int(parts[5]))

    def __str__(self) -> str:
        return (f"{self.schedule_id:<8} | Flight: {self.flight_id:<6} | {self.departure_date} {self.departure_time} | "
                f"Price: {self.ticket_price:,.0f} | Seats: {self.available_seats}")
