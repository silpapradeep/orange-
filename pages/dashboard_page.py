from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.pim_menu = (By.XPATH, "//span[text()='PIM']")
        self.user_dropdown = (By.CLASS_NAME, "oxd-userdropdown-tab")
        self.logout_btn = (By.XPATH, "//a[text()='Logout']")

    def navigate_to_pim(self):
        action = ActionChains(self.driver)
        pim_element = self.driver.find_element(*self.pim_menu)
        action.move_to_element(pim_element).click().perform()

    def logout(self):
        self.driver.find_element(*self.user_dropdown).click()
        self.driver.find_element(*self.logout_btn).click()
