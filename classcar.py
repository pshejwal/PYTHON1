'''
2. Create a class Car . Initialize its attributes - name, brand, color, year 
      Print all details and if year is less than 2000 print “ {car name } should go in scrap .
'''

class Car:
    def __init__(self,name,brand,color,year):
        self.car_name=name
        self.car_brand=brand
        self.car_color=color
        self.car_year=year

    def display(self):
        print("Car name is :",self.car_name)
        print("Its brand is:",self.car_brand)
        print("Colour of the car is",self.car_color)
        print("car year:",self.car_year)

        if self.car_year>2000:
            print(self.car_name,"should go in scarp")

c1 = Car("Swift", "Maruti", "Red", 1998)
c2 = Car("Thar", "Mahindra", "Black", 2022)

c1.display()
c2.display()