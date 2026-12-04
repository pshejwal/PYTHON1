import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Priya@123",
        database="temp1"
        
    )

    if connection.is_connected():
        print("Database connected successfully!")

        cursor = connection.cursor()
        '''
        query=("CREATE DATABASE temp1")
        cursor.execute(query)
        connection.commit()
        print("DATABASE CREATED SUCCESSFULLY")
        
        '''
        '''
        query=("CREATE TABLE temp_tb(name varchar(20),email varchar(20)) ")
        cursor.execute(query)
        connection.commit()
        print("TABLE CREATED SUCCESSFULLY")
        '''

        
        '''
        query=("DROP TABLE temp_tb")
        cursor.execute(query)
        connection.commit()
        print("TABLE DROP SUCCESSFULLY")
        '''
        

        query=("CREATE TABLE temp1(name varchar(20),address varchar(20),email varchar(20),phone int)")
        cursor.execute(query)
        connection.commit()
        

except Error as e:
    print(f"Error occurred: {e}")

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("Connection closed")
