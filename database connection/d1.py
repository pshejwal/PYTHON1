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
        ###single row insert
        '''
        query = ("INSERT INTO students(Student_ID,Student_Name,Gender,City,Course_ID,Admission_Year,D_ID) VALUES(117,'saie','Female','Thane',8,2022,10) ")
        cursor.execute(query)
        connection.commit()
        '''
     #inserting multiple row
    '''
        query = """
    INSERT INTO students
    (Student_ID, Student_Name, Gender, City, Course_ID, Admission_Year, D_ID)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    values = [
        (118, 'Saie', 'Female', 'Thane', 8, 2022, 10),
        (119, 'Rahul', 'Male', 'Mumbai', 1, 2023, 1),
        (120, 'Sneha', 'Female', 'Pune', 7, 2024, 2)
    ]
    cursor.executemany(query,values)
    connection.commit()
    '''

#update query
    '''
    query="UPDATE students SET City='alibaug' WHERE Student_Name='Saie'"
    cursor.execute(query)
    connection.commit()
    '''

#delete query
    '''
    query="DELETE FROM students WHERE Student_Name='Saie'"
    cursor.execute(query)
    connection.commit()
    '''

#select query
    '''
    cursor.execute("SELECT *FROM students")
    myresult=cursor.fetchall()
    for data in myresult:
        print(data)
    '''

except Error as e:
    print(f"Error occurred: {e}")

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("Connection closed")