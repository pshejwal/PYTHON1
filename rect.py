class Rectangle:

    def area(self, l, b):
        self.l = l
        self.b = b

        print("Area of Rectangle:", self.l * self.b)


r1 = Rectangle()
r1.area(10, 20)