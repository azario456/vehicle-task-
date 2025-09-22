from vehicle import Vehicle

class Truck(Vehicle):
    def __init__(self, fuel_consumption_per_trailer: float, trailers: int):
        self.fuel_consumption_per_trailer = fuel_consumption_per_trailer
        self.trailers = trailers
        self._fuel = 0.0

    def fill_up(self, liters: int):
        self._fuel += liters

    def drive(self, distance: float):
        required = (self.fuel_consumption_per_trailer * self.trailers / 100.0) * distance
        if required > self._fuel:
            raise ValueError("Not enough fuel for this distance")
        self._fuel -= required

    def remaining_fuel(self) -> float:
        return self._fuel

    def __str__(self):
        return f"Track ({self.trailers} trailers, {self.fuel_consumption_per_trailer} L/100km per trailer)"
