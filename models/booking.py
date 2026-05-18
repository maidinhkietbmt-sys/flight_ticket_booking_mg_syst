class Booking:
    """Represent one customer booking."""

    def __init__(self, booking_id: str, schedule_id: str, customer_name: str, number_of_tickets: int,
                 booking_date: str, ticket_price: float):
        self.booking_id = booking_id.strip()
        self.schedule_id = schedule_id.strip()
        self.customer_name = customer_name.strip()
        self.number_of_tickets = int(number_of_tickets)
        self.booking_date = booking_date.strip()
        self.ticket_price = float(ticket_price)

    @property
    def total_amount(self) -> float:
        return self.number_of_tickets * self.ticket_price

    def to_line(self) -> str:
        return "|".join([
            self.booking_id, self.schedule_id, self.customer_name,
            str(self.number_of_tickets), self.booking_date, str(self.ticket_price)
        ])

    @classmethod
    def from_line(cls, line: str):
        parts = line.strip().split('|')
        if len(parts) != 6:
            raise ValueError('Invalid booking record format')
        return cls(parts[0], parts[1], parts[2], int(parts[3]), parts[4], float(parts[5]))

    def __str__(self) -> str:
        return (f"{self.booking_id:<8} | Schedule: {self.schedule_id:<8} | {self.customer_name:<20} | "
                f"Tickets: {self.number_of_tickets:<3} | Date: {self.booking_date} | Total: {self.total_amount:,.0f}")
