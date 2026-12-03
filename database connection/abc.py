
#adding single row in a table
#insert_query = "INSERT INTO employees(EmployeeID, FirstName, LastName, Email, Salary, HireDate, Gender, DepartmentID)VALUES(10, 'Virat', 'Kohli', 'virat@gmail.com', 80000, '2026-11-26', 'M', 1)"

        #cursor.execute(insert_query)
        #connection.commit()

#######adding new row in dept table using table #####
#insert_query = """INSERT INTO departments(departmentid, departmentname, location) VALUES (%s, %s, %s)"""
# #values = (7, "social media", "Mumbai"),
#cursor.execute(insert_query, values)
 #connection.commit()

'''inserting more than one row
        insert_query = """INSERT INTO departments
        (departmentid, departmentname, location)
        VALUES (%s, %s, %s)"""

        values = [
            (8, "social media", "Mumbai"),
            (9,"PR","pune"),
            (10,"NGO","Bangalore")
        ]
        cursor.executemany(insert_query, values)
        connection.commit()
'''

        #update record
'''
        query="UPDATE employees SET LastName='Sharma' where FirstName='virat'"
        cursor.execute(query)
        connection.commit()
''' 
 # Delete record
       # Parent_query = "DELETE FROM employee_project WHERE EmployeeID=1"
        #cursor.execute(Parent_query)
       # connection.commit()

        #print(cursor.rowcount, "Record(s) deleted successfully!")

#select *from table 
#cursor.execute("SELECT *FROM departments")
 #   myresult=cursor.fetchall()
  #  for data in myresult:
   #     print(data)
'''
   cursor.execute("SELECT *FROM departments where Location='Delhi'")
       myresult=cursor.fetchall()
       for data in myresult:
           print(data)
'''

import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Priya@123",
        database="d1"
    )

    if connection.is_connected():
        print("Database connected successfully!")

        cursor = connection.cursor()

        query = """
        SELECT s.Student_Name, d.D_Name
        FROM students s
        INNER JOIN dept d
        ON s.D_ID = d.D_ID
        """

        cursor.execute(query)

        result = cursor.fetchall()

        for row in result:
            print(row)

except Error as e:
    print(f"Error occurred: {e}")

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("Connection closed")
