import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Kartik@22",
        database = "employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print("connected")
        insert_query = "INSERT INTO Employees(FirstName,LastName,Email,Salary,Gender,DepartmentID) VALUES('Virat','Kohli','virat@gmail',1000000,'M',4)"
        cursor.execute(insert_query)
        connection.commit()
except Error as e:
        print(f"Error occured - {e}")

finally:
    if connection is not locals() and connection.is_connected():
        print("Connection closed")
        cursor.close()
        connection.close()
