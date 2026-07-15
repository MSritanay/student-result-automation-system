from sqlalchemy import text
from db_connection import engine


# -----------------------------------
# CREATE DATABASE CONNECTION
# -----------------------------------

with engine.connect() as connection:

    # -----------------------------------
    # CREATE STUDENTS TABLE
    # -----------------------------------

    connection.execute(text("""

        CREATE TABLE IF NOT EXISTS students (

            reg_no VARCHAR(20) PRIMARY KEY,

            student_name VARCHAR(100),

            branch VARCHAR(50)

        )

    """))


    # -----------------------------------
    # CREATE SEMESTER RESULTS TABLE
    # -----------------------------------

    connection.execute(text("""

        CREATE TABLE IF NOT EXISTS semester_results (

            id SERIAL PRIMARY KEY,

            reg_no VARCHAR(20),
                            
            student_name VARCHAR(100),

            semester VARCHAR(20),

            sgpa FLOAT,

            cgpa FLOAT,

            total_credits INTEGER,

            credits_secured INTEGER

        )

    """))


    # -----------------------------------
    # CREATE SUBJECT RESULTS TABLE
    # -----------------------------------

    connection.execute(text("""

        CREATE TABLE IF NOT EXISTS subject_results (

            id SERIAL PRIMARY KEY,

            reg_no VARCHAR(20),

            exam_month VARCHAR(50),

            semester VARCHAR(20),

            subject_code VARCHAR(20),

            subject_name VARCHAR(200),

            internal_marks VARCHAR(10),

            external_marks VARCHAR(10),

            total_marks VARCHAR(10),

            grade VARCHAR(5),

            grade_points INTEGER,

            result VARCHAR(20)

        )

    """))


    # -----------------------------------
    # SAVE CHANGES
    # -----------------------------------

    connection.commit()


print("Tables created successfully!")