from starter import DATABASE_NAME
import sqlite3

def read_student_info():
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        sql = "SELECT * FROM student_info"
        cursor.execute(sql)

        rows = cursor.fetchall()
        print("-------------STUDENT INFORMATION-------------")
        print("ID | Matric_number | Email | Department | Age | Faculty ")
        for row in rows:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} |{row[5]}")



read_student_info()
            