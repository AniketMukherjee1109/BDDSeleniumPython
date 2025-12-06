from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class GooglePage:
    def __init__(self, driver):
        self.driver = driver
        self.search_box = (By.NAME, "q")

    def enter_search_term(self, term):
        try:
            search_field = self.driver.find_element(*self.search_box)
            search_field.clear()
            search_field.send_keys(term)
        except:
            print("Search box not found.")

    def submit_search(self):
        try:
            self.driver.find_element(*self.search_box).send_keys(Keys.RETURN)
        except:
            print("Unable to submit search.")

    def is_results_page_displayed(self):
        return "search" in self.driver.current_url