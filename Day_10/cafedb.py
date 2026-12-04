import mysql
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Kartik@22"
    )


    if connection.is_connected():
        print("Connected.")
        cursor = connection.cursor()

    create_db = ("CREATE DATABASE cafedb")
    cursor.execute(create_db)
    connection.commit()

except Error as e:
    print(f'Error Occurred - {e}')

finally:
    if connection is not locals() and connection.is_connected():
        print("Connection Closed.")
        cursor.close()
        connection.close()