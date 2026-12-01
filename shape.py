# single inheritance
import math

class shape:#parent class
    def calc_area():
        pass
    def calc_peri():
        pass

class circle(shape):#child class

    def __init__(self,r):
        self.r=r
    def calc_area(self):
        return math.pi*r*r
    def calc_peri(self):
        return 2*math.pi*r
r=4
c1=circle(r)
c_area=round(c1.calc_peri(),2)
c_peri=c1.calc_area()
print("Area of circle=",c_area)
print("perimeter of circle=",c_peri)


