from starter import DATABASE_NAME
import sqlite3



def delete_student_info(student_id):
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        sql = "DELETE FROM student_info WHERE id = ?"

        cursor.execute(sql, (student_id,))

    print(f"Student Information deleted")


student_id = input("Enter The Id of the student to be deleted: ")

delete_student_info(student_id)

