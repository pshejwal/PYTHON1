'''
class vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")

class car(vehicle):
    def car_info(self):
        print("Inside car class")

class sports_car(car):
    def sportscar_info(Self):
        print("Inside the sports car class")

s=sports_car()
s.vehicle_info()
s.car_info()
s.sportscar_info()
'''

class father:
    def father_info(self):
        print("This is father class")

class mother(father):
    def mother_info(self):
        print("This is mother class")

class child(mother):
    def child_info(self):
        print("This is child class")

c=child()
c.father_info()
c.mother_info()
c.child_info()