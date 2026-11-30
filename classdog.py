'''
1. Create a class named as Dog 
Send its name and breed as parameters to object and print . 
Create 5 objects of dog class and print values .
'''

class Dog:
    def __init__(self,name,breed):
        self.dog_name=name
        self.breed=breed

    def display(self):
        print("Dog name",self.dog_name)
        print("Dog breed",self.breed)

d1 = Dog("Tommy", "Labrador")
d2 = Dog("Rocky", "German Shepherd")
d3 = Dog("Bruno", "Pug")
d4 = Dog("Max", "Golden Retriever")
d5 = Dog("Charlie", "Bulldog")

d1.display()
d2.display()
d3.display()
d4.display()
d5.display()