from selenium import webdriver
import time

# Import custom functions
from scraper.login import login_student
from scraper.dashboard_scraper import scrape_dashboard
from scraper.results_scraper import scrape_results
from scraper.utils import save_to_csv
from database.insert_data import insert_dataframe


# -----------------------------------
# GENERATING ROLL NUMBERS
# -----------------------------------

students = []

for i in range(1, 65):

    roll_no = f"22671A12{str(i).zfill(2)}"

    students.append(roll_no)

for i in range(1, 6):

    roll_no = f"23675A12{str(i).zfill(2)}"

    students.append(roll_no)


# -----------------------------------
# LOOPING ALL STUDENTS
# -----------------------------------

for REG_NO in students:

    PASSWORD = REG_NO

    print(f"\nProcessing Student: {REG_NO}")

    try:

        # -----------------------------------
        # OPEN CHROME
        # -----------------------------------

        driver = webdriver.Chrome()

        # -----------------------------------
        # LOGIN
        # -----------------------------------

        login_status = login_student(
            driver,
            REG_NO,
            PASSWORD
        )

        if not login_status:
            print(f"Login failed for {REG_NO}")
            continue

        # -----------------------------------
        # SCRAPE DASHBOARD DATA
        # -----------------------------------

        dashboard_df = scrape_dashboard(
            driver,
            REG_NO
        )

        # Save dashboard data
        save_to_csv(
            dashboard_df,
            "data/all_dashboard_data.csv"
        )

        #inserting data to database(postgreSQL)
        # -----------------------------------
        # INSERT STUDENT DATA
        # -----------------------------------

        student_df = dashboard_df[[
            "reg_no",
            "student_name",
            "branch"
        ]].drop_duplicates()

        insert_dataframe(
            student_df,
            "students"
        )


        # -----------------------------------
        # INSERT SEMESTER RESULTS
        # -----------------------------------

        semester_df = dashboard_df[[
            "reg_no",
            "semester",
            "sgpa",
            "cgpa",
            "total_credits",
            "credits_secured"
        ]]

        insert_dataframe(
            semester_df,
            "semester_results"
        )

        # -----------------------------------
        # GET STUDENT DETAILS
        # -----------------------------------

        student_name = dashboard_df.iloc[0]["student_name"]

        branch = dashboard_df.iloc[0]["branch"]

        # -----------------------------------
        # SCRAPE SUBJECT RESULTS
        # -----------------------------------

        results_df = scrape_results(
            driver,
            REG_NO,
            student_name,
            branch
        )

        # Save results data
        save_to_csv(
            results_df,
            "data/all_subject_results.csv"
        )
        
        #inserting data to database(postgreSQL)
        # -----------------------------------
        # RENAME COLUMNS
        # -----------------------------------

        results_df = results_df.rename(columns={

            "internal": "internal_marks",

            "external": "external_marks",

            "total": "total_marks"

        })


        # -----------------------------------
        # INSERT SUBJECT RESULTS
        # -----------------------------------

        subject_df = results_df[[
            "reg_no",
            "exam_month",
            "semester",
            "subject_code",
            "subject_name",
            "internal_marks",
            "external_marks",
            "total_marks",
            "grade",
            "grade_points",
            "result"
        ]]

        insert_dataframe(
            subject_df,
            "subject_results"
        )
        print("\nStudent completed successfully!")

        # -----------------------------------
        # WAIT BEFORE NEXT STUDENT
        # -----------------------------------

        print("Waiting before next student...")

        time.sleep(5)

    except Exception as e:

        print(f"Error for {REG_NO}")

        print(e)

    finally:

        driver.quit()