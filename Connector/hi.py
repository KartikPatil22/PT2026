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
        # insert_query = "INSERT INTO Employees(FirstName,LastName,Email,Salary,Gender,DepartmentID) VALUES('Virat','Kohli','virat@gmail',1000000,'M',4)"
        # cursor.execute(insert_query)
        # connection.commit()
        insert_query2 = """INSERT INTO Departments(Dept_name,HOD) 
            VALUES(%s,%s)"""
        # insert_query3 = "DELETE FROM Departments WHERE DepartmentID = 6"
        values = ("ED","Dr.Jatin")
        cursor.execute(insert_query2,values)
        connection.commit()
except Error as e:
        print(f"Error occured - {e}")

finally:
    if connection is not locals() and connection.is_connected():
        print("Connection closed")
        cursor.close()
        connection.close()
