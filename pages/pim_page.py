from selenium.webdriver.common.by import By

class PimPage:
    def __init__(self, driver):
        self.driver = driver
        self.add_employee_btn = (By.XPATH, "//a[text()='Add Employee']")
        self.first_name = (By.NAME, "firstName")
        self.last_name = (By.NAME, "lastName")
        self.save_btn = (By.XPATH, "//button[@type='submit']")
        self.employee_list = (By.XPATH, "//a[text()='Employee List']")
        self.rows = (By.XPATH, "//div[@class='oxd-table-body']/div")

    def add_employee(self, fname, lname):
        self.driver.find_element(*self.add_employee_btn).click()
        self.driver.find_element(*self.first_name).send_keys(fname)
        self.driver.find_element(*self.last_name).send_keys(lname)
        self.driver.find_element(*self.save_btn).click()

    def open_employee_list(self):
        self.driver.find_element(*self.employee_list).click()

    def verify_employee(self, fname, lname):
        rows = self.driver.find_elements(*self.rows)
        full_name = fname + " " + lname
        for row in rows:
            if full_name in row.text:
                print(f"{full_name} - Name Verified ✅")
                return True
        return False
