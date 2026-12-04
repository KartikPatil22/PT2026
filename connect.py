import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = 'Kartik@22',
        database = 'university_db'
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected")

        # query1 = ("INSERT INTO Departments(Dept_id,Dept_name,HOD) VALUES(6,'ED','Sanjay'),(7,'CICD','Omkar'),(8,'ASDD','Tanmay')")
        # result1 = cursor.execute(query1)
        # query2 = ("UPDATE Student SET City = 'Delhi' WHERE Student_id = 101")
        # result2 = cursor.execute(query2)
        # query3 = ("DELETE FROM Enrollments WHERE Marks = 85")
        # result3 = cursor.execute(query3)
        # cursor.execute("SELECT * FROM Student ORDER BY Student_name")
        # result = cursor.fetchall()
        # for data in result:
        #     print(data)
        cursor.execute("SELECT d.Dept_name,s.Student_name FROM Departments d LEFT JOIN Student s ON d.Dept_id = s.Dept_id")
        result = cursor.fetchall()
        for data in result:
            print(data)
        connection.commit() 



except Error as e:
    print(f'Error Occurred - {e}')

finally:
    if connection is not locals() and connection.is_connected():
        print("Connection Closed.")
        cursor.close()
        connection.close()
