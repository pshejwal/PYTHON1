import csv

with open(r"C:\Users\pshej\OneDrive\Desktop\PYTHON1\product_management.csv", newline='') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)