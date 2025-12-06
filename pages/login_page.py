import time

from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_field = (By.ID, "username")
        self.password_field = (By.ID, "password")
        self.login_button = (By.CSS_SELECTOR, "button.radius")

    def enter_username(self, username):
        try:
            self.driver.find_element(*self.username_field).send_keys("tomsmith")
        except:
            print("Username field not found.")

    time.sleep(3)

    def enter_password(self, password):
        try:
            self.driver.find_element(*self.password_field).send_keys("SuperSecretPassword!")
        except:
            print("Password field not found.")

    time.sleep(3)

    def click_login(self):
        try:
            self.driver.find_element(*self.login_button).click()
        except:
            print("Login button not found.")

    time.sleep(3)