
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
        # insert_query3 = "INSERT INTO Departments(Dept_id,Dept_name,HOD) VALUES(%s,%s,%s)"
        # values = (10,"ED","armaan")
        # cursor.execute(insert_query3,values)
        # cursor.execute("SELECT * FROM Departments")
        # result = cursor.fetchall()
        # for data in result:
        #      print(data)
        # cursor.execute("SELECT * FROM Employees ORDER BY FirstName")
        # result1 = cursor.fetchall()
        # for data in result1:
        #      print(data)
        cursor.execute("SELECT s.FirstName,d.DepartmentName FROM Employees s LEFT JOIN Departments d ON s.DepartmentID=d.DepartmentID")
        result1 = cursor.fetchall()
        for data in result1:
            print(data)     
        # connection.commit()
except Error as e:
        print(f"Error occured - {e}")

finally:
    if connection is not locals() and connection.is_connected():
        print("Connection closed")
        cursor.close()
        connection.close()

