'''
import math
import random

class circle:
    def area(self):
        r = random.randint(1, 10)
        a = math.pi * r * r
        print("Radius =", r)
        print("Area of circle =", a)

    def perimeter(self):
        r = random.randint(1, 10)
        p = 2 * math.pi * r
        print("Radius =", r)
        print("Perimeter of circle =", p)

c = circle()
c.area()
c.perimeter()
'''

class course_info:
    collegeName="Saraswati"
    courseName="Python"
    duration="1 month"

    def shownInfo(self):
        print("My Course is ",self.courseName"of duration",duration,"at",collegeName )
c=course_info()
c.shownInfo()
