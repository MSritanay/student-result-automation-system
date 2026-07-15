from selenium.webdriver.common.by import By
import time


def login_student(driver, REG_NO, PASSWORD):

    # Open Website
    driver.get("https://exams.jbiet.edu.in/Login.aspx")

    # Wait for page load
    time.sleep(2)

    # Find username field
    username = driver.find_element(
        By.ID,
        "ContentPlaceHolder1_txtUsername"
    )

    # Enter username
    username.send_keys(REG_NO)

    # Find password field
    password = driver.find_element(
        By.ID,
        "ContentPlaceHolder1_txtPassword"
    )

    # Enter password
    password.send_keys(PASSWORD)

    # Find login button
    login_button = driver.find_element(
        By.ID,
        "ContentPlaceHolder1_btnLogin"
    )

    # Click login button
    login_button.click()

    # Wait after login
    time.sleep(5)

    # Check login status
    if "Login.aspx" in driver.current_url:
        return False

    return True