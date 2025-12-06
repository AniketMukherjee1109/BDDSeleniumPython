from selenium.webdriver.common.by import By

class WebTablePage:
    def __init__(self, driver):
        self.driver = driver
        self.table_xpath = "//table[@id='employeeTable']"

    def get_table_data(self):
        """Return all rows as a list of lists"""
        rows = self.driver.find_elements(By.XPATH, f"{self.table_xpath}//tbody/tr")
        table_data = []
        for row in rows:
            cols = row.find_elements(By.XPATH, ".//td")
            table_data.append([col.text for col in cols])
        return table_data

    def click_action_for_employee(self, name):
        """
        Clicks the 'Action' button for the employee whose Name matches the provided name.
        """
        rows = self.driver.find_elements(By.XPATH, f"{self.table_xpath}//tbody/tr")
        for row in rows:
            name_cell = row.find_element(By.XPATH, ".//td[1]")
            if name_cell.text.strip().lower() == name.lower():
                action_button = row.find_element(By.XPATH, ".//td[last()]/button")
                action_button.click()
                print(f"Clicked action button for {name}")
                return
        print(f"No match found for {name}")
