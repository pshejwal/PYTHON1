'''
def deco_example(func):
    def wrapper():
        print("Before")
        func()
        print("After")

    return wrapper


@deco_example
def greet():
    print("Hello world")


greet()
'''

def changecase(func):
    def myinner():
        return func().upper()
    return myinner


@changecase
def myfunction():
    return "Hello world"


@changecase
def otherfunc():
    return "bye bye"


print(myfunction())
print(otherfunc())