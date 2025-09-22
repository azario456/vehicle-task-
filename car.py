from vehicle import Vehicle

class Car(Vehicle):
    def __init__(self, fuel_consumption: float):
        self.fuel_consumption = fuel_consumption  # л/100 км
        self._fuel = 0.0

    def fill_up(self, liters: int):
        self._fuel += liters

    def drive(self, distance: float):
        required = (self.fuel_consumption / 100.0) * distance
        if required > self._fuel:
            raise ValueError("Not enough fuel for this distance")
        self._fuel -= required

    def remaining_fuel(self) -> float:
        return self._fuel

    def __str__(self):
        return f"Car (consumption {self.fuel_consumption} L/100km)"