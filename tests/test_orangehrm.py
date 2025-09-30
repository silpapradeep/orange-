import time
import pytest
from utils.driver_setup import get_driver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PimPage

def test_orangehrm_workflow():
    driver = get_driver()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Login
    login_page = LoginPage(driver)
    login_page.login("Admin", "admin123")

    # Navigate to PIM
    dashboard = DashboardPage(driver)
    dashboard.navigate_to_pim()

    # Add Employees
    pim_page = PimPage(driver)
    employees = [("John", "Smith"), ("Alice", "Brown"), ("David", "Wilson")]
    for emp in employees:
        pim_page.add_employee(emp[0], emp[1])
        time.sleep(2)

    # Verify Employees
    pim_page.open_employee_list()
    time.sleep(3)

    for emp in employees:
        assert pim_page.verify_employee(emp[0], emp[1])

    # Logout
    dashboard.logout()
    driver.quit()
