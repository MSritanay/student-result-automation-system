import pandas as pd

# from database.insert_data import insert_dataframe
from insert_data import insert_dataframe


# -----------------------------------
# LOAD DASHBOARD CSV
# -----------------------------------

dashboard_df = pd.read_csv(
    "data/all_dashboard_data.csv"
)

print("Dashboard CSV loaded successfully!")


# -----------------------------------
# CREATE STUDENTS TABLE DATA
# -----------------------------------

student_df = dashboard_df[[

    "reg_no",

    "student_name",

    "branch"

]].drop_duplicates()


# -----------------------------------
# INSERT INTO STUDENTS TABLE
# -----------------------------------

insert_dataframe(
    student_df,
    "students"
)


# -----------------------------------
# CREATE SEMESTER RESULTS DATA
# -----------------------------------

semester_df = dashboard_df[[

    "reg_no",

    "student_name",

    "semester",

    "sgpa",

    "cgpa",

    "total_credits",

    "credits_secured"

]]


# -----------------------------------
# INSERT INTO SEMESTER RESULTS
# -----------------------------------

insert_dataframe(
    semester_df,
    "semester_results"
)


# -----------------------------------
# LOAD SUBJECT RESULTS CSV
# -----------------------------------

results_df = pd.read_csv(
    "data/all_subject_results.csv"
)

print("Subject Results CSV loaded successfully!")


# -----------------------------------
# RENAME COLUMNS
# -----------------------------------

results_df = results_df.rename(columns={

    "internal": "internal_marks",

    "external": "external_marks",

    "total": "total_marks"

})


# -----------------------------------
# CREATE SUBJECT RESULTS DATA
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


# -----------------------------------
# INSERT INTO SUBJECT RESULTS
# -----------------------------------

insert_dataframe(
    subject_df,
    "subject_results"
)


print("\nAll CSV data inserted into PostgreSQL successfully!")