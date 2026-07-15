from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time


def scrape_results(driver, REG_NO, student_name, branch):

    # -----------------------------------
    # CLICK MENU BUTTON
    # -----------------------------------

    menu_button = driver.find_element(
        By.CLASS_NAME,
        "meanmenu-reveal"
    )

    menu_button.click()

    # Wait for menu animation
    time.sleep(2)

    # -----------------------------------
    # CLICK SEM RESULT
    # -----------------------------------

    sem_result = driver.find_element(
        By.XPATH,
        "//a[contains(@href, 'GradeCard.aspx')]"
    )

    # Scroll to element
    driver.execute_script(
        "arguments[0].scrollIntoView();",
        sem_result
    )

    time.sleep(2)

    # JavaScript click
    driver.execute_script(
        "arguments[0].click();",
        sem_result
    )

    # Wait for page load
    time.sleep(5)

    # -----------------------------------
    # GET ALL EXAM MONTH OPTIONS
    # -----------------------------------

    exam_dropdown_element = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located(
            (By.ID, "cBody_ddlexammy")
        )
    )

    exam_dropdown = Select(exam_dropdown_element)

    # -----------------------------------
    # STORE ONLY TEXT VALUES
    # -----------------------------------

    # below commented code is for selecting all the exam months
    # exam_months = []

    # for option in exam_dropdown.options:

    #     option_text = option.text.strip()

    #     if option_text != "Select exammy":
    #         exam_months.append(option_text)

    # below code is to select only May 2026 exam month
    exam_months=["May-2026"]

    all_results = []

    # -----------------------------------
    # LOOP THROUGH EXAM MONTHS
    # -----------------------------------

    for exam_month in exam_months:

        print(f"\nProcessing Exam Month: {exam_month}")

        # Re-find dropdown every time
        exam_dropdown = Select(
            driver.find_element(
                By.ID,
                "cBody_ddlexammy"
            )
        )

        # Select exam month
        exam_dropdown.select_by_visible_text(exam_month)

        # Wait for ASP.NET refresh
        time.sleep(5)

        # -----------------------------------
        # GET SEMESTER DROPDOWN
        # -----------------------------------

        semester_dropdown = Select(
            WebDriverWait(driver, 20).until(
                EC.presence_of_element_located(
                    (By.ID, "cBody_ddlSemester")
                )
            )
        )

        semester_values = []

        for option in semester_dropdown.options:

            semester_text = option.text.strip()

            if semester_text not in["Select", "Select Semester"]:
                semester_values.append(semester_text)

        # LOOP THROUGH SEMESTERS
        for semester in semester_values:

            print(f"Semester: {semester}")

            # Re-find semester dropdown
            semester_dropdown = Select(
                driver.find_element(
                    By.ID,
                    "cBody_ddlSemester"
                )
            )

            # Select semester
            semester_dropdown.select_by_visible_text(semester)

            time.sleep(4)

            # -----------------------------------
            # CLICK VIEW BUTTON
            # -----------------------------------

            view_button = driver.find_element(
                By.ID,
                "cBody_btnview"
            )

            view_button.click()

            time.sleep(5)

            print("Result loaded")

            # -----------------------------------
            # EXTRACT RESULTS TABLE
            # -----------------------------------

            results_table = driver.find_element(
                By.ID,
                "cBody_dgvstdresult"
            )

            rows = results_table.find_elements(By.TAG_NAME, "tr")

            for row in rows:

                columns = row.find_elements(By.TAG_NAME, "td")

                if len(columns) > 0:

                    row_data = []

                    for column in columns:
                        row_data.append(column.text)

                    if len(row_data) < 8:
                        continue

                    all_results.append({
                        "reg_no": REG_NO,
                        "student_name": student_name,
                        "branch": branch,
                        "exam_month": exam_month,
                        "semester": semester,
                        "subject_code": row_data[0],
                        "subject_name": row_data[1],
                        "internal": row_data[2],
                        "external": row_data[3],
                        "total": row_data[4],
                        "grade": row_data[5],
                        "grade_points": row_data[6],
                        "result": row_data[7]
                    })

    # -----------------------------------
    # CREATE DATAFRAME
    # -----------------------------------

    results_df = pd.DataFrame(all_results)

    return results_df