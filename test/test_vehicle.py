import pytest
from car import Car
from truck import Truck

def test_car_fill_and_drive():
    car = Car(10)  # 10л/100 км
    car.fill_up(50)
    car.drive(200)  # нужно 20л
    assert round(car.remaining_fuel(), 2) == 30.0

def test_car_not_enough_fuel():
    car = Car(8)
    car.fill_up(5)
    with pytest.raises(ValueError):
        car.drive(200)

def test_track_fill_and_drive():
    track = Truck(15, 2)  # 15л на прицеп, 2 прицепа = 30л/100 км
    track.fill_up(100)
    track.drive(200)  # нужно 60л
    assert round(track.remaining_fuel(), 2) == 40.0

def test_track_not_enough_fuel():
    track = Truck(20, 3)
    track.fill_up(10)
    with pytest.raises(ValueError):
        track.drive(100)