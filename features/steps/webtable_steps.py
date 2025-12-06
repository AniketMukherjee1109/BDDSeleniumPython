from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.webtable_page import WebTablePage

@given("I open the dynamic webtable page")
def step_impl(context):
    service = Service(ChromeDriverManager().install())
    context.driver = webdriver.Chrome(service=service)
    context.driver.maximize_window()
    context.driver.get("file:///C:/Users/Aniket%20Mukherjee/OneDrive/Desktop/employeeTable.html")
    context.webtable = WebTablePage(context.driver)

@when('I click the action button for "{name}"')
def step_impl(context, name):
    context.webtable.click_action_for_employee(name)

@then('I should see the details page for "{name}"')
def step_impl(context, name):
    assert name.lower() in context.driver.page_source.lower()
    context.driver.quit()
