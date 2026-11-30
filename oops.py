class person:
   

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def getage(self):
        return self.age

p1=person("priya",10)
p_name=p1.name
print("Name=",p_name)

p_age=p1.age
print("Age",p_age)

