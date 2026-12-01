import sqlite3

DATABASE_NAME ="student_info.db"

def create_database():
    with sqlite3.connect(DATABASE_NAME) as conn:
        cursor = conn.cursor()
        sql = """
        CREATE TABLE IF NOT EXISTS student_info(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Matric_number VARCHAR(50) NOT NULL,
        Email VARCHAR(50) NOT NULL,
        Department VARCHAR(100) NOT NULL,
        Age VARCHAR(10) NOT NULL,
        Faculty VARCHAR(100) NOT NULL
        )
        """

        cursor.execute(sql)


create_database()