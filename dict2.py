##1. create a student dictionary to store a student's details:
'''
student_dict = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}
'''

#i) Display the complete dictionary.
#print(student_dict)

#ii) Write a program to display the student's age using the key Age.
#print("student age:",student_dict["Age"])

'''
2. Create a dictionary named products with the following data:
		'Laptop': 50000,
		'Mouse': 500,
		'Keyboard': 1000
		i) display the price of Mouse.
		ii) update price of keyboard to 1200
    '''
'''
products={
    "laptop":50000,
    "Mouse":500,
    "keyboard":1000
}


i) display the price of Mouse.
print("price of mouse",products["Mouse"])

ii) update price of keyboard to 1200
products["keyboard"]=1200
print("updated successfully:",products)
'''

'''
3.Write a function calculate_grade() that accepts marks and returns:

	A for marks >= 90
	B for marks >= 75
	C for marks >= 50
	F for marks < 50


def calculate_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 75:
        return "B"

    elif marks >= 50:
        return "C"

    else:
        return "F"


marks = int(input("Enter marks: "))
grade = calculate_grade(marks)
print("Grade:", grade)
'''

#4. Write a function reverse_number() that accepts an integer and returns the reversed number.
def reverse_number(num):

    rev = 0

    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10

    return rev


num = int(input("Enter a number: "))
result = reverse_number(num)
print("Reversed Number:", result)