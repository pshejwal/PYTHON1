class calculator:
    def __init__(self,n1,n2):
        self.n1=n1
        self.n2=n2

    def add(self):
        print("Addition of given 2 numbers=",self.n1+self.n2)

    def sub(self):
        print("Subtraction of given 2 numbers=",self.n1-self.n2)

    def mul(self):
        print("Multiplication of given 2 numbers=",self.n1-self.n2)

    def div(self):
        print("Division of given 2 numbers=",self.n1/self.n2)

c=calculator(20,10)
c1=calculator
c.add()
c.sub()
c.mul()
c.div()