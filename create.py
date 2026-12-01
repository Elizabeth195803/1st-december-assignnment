from starter import DATABASE_NAME
import sqlite3

def student_info_database(Matric_number, Email, Department, Age, Faculty):
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()

        sql = """
        INSERT INTO student_info(Matric_number, Email, Department, Age, Faculty)

        VALUES (?, ?, ?, ?, ?)
        """
        cursor.execute(sql, (Matric_number, Email, Department, Age, Faculty))

    print(f"Student Info Added Successfully.")


Matric_number = input("Enter Matric Number: ")
Email = input("Enter Email: ")
Department = input("Enter Department: ")
Age = int(input("Enter Age: "))
Faculty = input("Enter Faculty: ")

student_info_database(Matric_number, Email, Department, Age, Faculty)
