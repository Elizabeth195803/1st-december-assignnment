from starter import DATABASE_NAME
import sqlite3


def update_student_info(id, upd_Matric_number, upd_Email, upd_Department, upd_Age, upd_Faculty):
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        sql = """
        UPDATE student_info
        SET
        Matric_number = ?,
        Email = ?,
        Department = ?,
        Age = ?,
        Faculty = ?
        WHERE id = ?
        """

        cursor.execute(sql,(upd_Matric_number, upd_Email, upd_Department, upd_Age, upd_Faculty, id),
        )


        print("Student Information Updated Successfully.")
    


student_id = int(input("Enter id of the student: "))
Matric_number = input("Enter Updated Matric Number: ")
Email = input("Enter Updated Email: ")
Department = input("Enter Updated Department: ")
Age = int(input("Enter Updated Age: "))
Faculty = input("Enter Updated Faculty: ")

update_student_info(student_id, Matric_number, Email, Department, Age, Faculty)