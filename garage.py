from vehicles import *

class Garage:
    def __init__(self, cars = None, capacity: int = 2):
        self._cars = list(cars or [])
        if capacity <=0: 
            raise ValueError("can not be less than 1")
        self.capacity = capacity
    
    def add_car(self, car: Vehicle) -> None:
        if len(self._cars) < self.capacity:
            self._cars.append(car)
        else:
            print("no space for car")

    def find_car(self, car_id: str) -> Vehicle:
        for i in range(len(self._cars)):
            if self._cars[i].car_id == car_id:
                return self._cars[i] 
        return None

    def get_all_cars(self) -> list[Vehicle]:
        print("*****************GARAGE*****************")
        for car in self._cars:
            print ("Car ID:", car.car_id)
            print ("model:", car.model)
            print()