class vehicle:
    def vehicle_info(Self):
        print("Inside vehicle class")

class car(vehicle):
    def car_info(self):
        print("Inside car class")

class Truck(vehicle):
    def truck_info(self):
        print("inside truck class")

class sportsCar(car,Truck):
    def sports_car_info(self):
        print("Inside sportscar class")

s_Car=sportsCar()
s_Car.vehicle_info()
s_Car.car_info()
s_Car.truck_info()
s_Car.sports_car_info()