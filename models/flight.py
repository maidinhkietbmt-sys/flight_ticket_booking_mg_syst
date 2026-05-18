class Flight:
    """Represent one flight route."""

    def __init__(self, flight_id: str, airline: str, origin: str, destination: str, duration: str):
        self.flight_id = flight_id.strip()
        self.airline = airline.strip()
        self.origin = origin.strip()
        self.destination = destination.strip()
        self.duration = duration.strip()

    @property
    def route(self) -> str:
        return f"{self.origin} -> {self.destination}"

    def to_line(self) -> str:
        return "|".join([self.flight_id, self.airline, self.origin, self.destination, self.duration])

    @classmethod
    def from_line(cls, line: str):
        parts = line.strip().split('|')
        if len(parts) != 5:
            raise ValueError('Invalid flight record format')
        return cls(*parts)

    def __str__(self) -> str:
        return f"{self.flight_id:<8} | {self.airline:<18} | {self.origin:<15} -> {self.destination:<15} | {self.duration}"
