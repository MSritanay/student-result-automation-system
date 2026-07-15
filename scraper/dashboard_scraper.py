from selenium.webdriver.common.by import By
import pandas as pd


def scrape_dashboard(driver, REG_NO):

    # -----------------------------------
    # EXTRACT STUDENT NAME
    # -----------------------------------

    student_full_text = driver.find_element(
        By.ID,
        "cBody_lblSname"
    ).text

    # -----------------------------------
    # SPLIT NAME AND BRANCH
    # -----------------------------------

    student_name = student_full_text.split("(")[0].strip()

    branch = student_full_text.split("(")[1].replace(")", "").strip()

    print("\nStudent Name:")
    print(student_name)

    print("\nBranch:")
    print(branch)

    # -----------------------------------
    # EXTRACT SGPA TABLE
    # -----------------------------------

    sgpa_table = driver.find_element(
        By.ID,
        "cBody_gvSGPA_CGPA"
    )

    # Get all rows
    sgpa_rows = sgpa_table.find_elements(By.TAG_NAME, "tr")

    dashboard_data = []

    print("\nSGPA DETAILS:\n")

    for row in sgpa_rows:

        columns = row.find_elements(By.TAG_NAME, "td")

        if len(columns) > 0:

            row_data = []

            for column in columns:
                row_data.append(column.text)

            # -----------------------------------
            # CREATE STRUCTURED DATA
            # -----------------------------------

            dashboard_data.append({
                "reg_no": REG_NO,
                "student_name": student_name,
                "branch": branch,
                "semester": row_data[0],
                "sgpa": row_data[1],
                "cgpa": row_data[2],
                "total_credits": row_data[3],
                "credits_secured": row_data[4]
            })

    # -----------------------------------
    # CREATE DATAFRAME
    # -----------------------------------

    dashboard_df = pd.DataFrame(dashboard_data)

    return dashboard_df