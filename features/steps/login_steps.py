from behave import given, when, then
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage

@given("I launch the browser")
def step_impl(context):
    service = Service(ChromeDriverManager().install())
    context.driver = webdriver.Chrome(service=service)
    context.driver.get("https://the-internet.herokuapp.com/login")
    context.login_page = LoginPage(context.driver)

@when("I enter username and password")
def step_impl(context):
    context.login_page.enter_username("testuser")
    context.login_page.enter_password("testpass")

@when("I click the login button")
def step_impl(context):
    context.login_page.click_login()

@then("I should see the homepage")
def step_impl(context):
    assert "example" in context.driver.title.lower()
