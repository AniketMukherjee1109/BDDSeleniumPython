from behave import given, when, then
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.google_page import GooglePage

@given("I open the Google homepage")
def step_impl(context):
    service = Service(ChromeDriverManager().install())
    context.driver = webdriver.Chrome(service=service)
    context.driver.get("https://www.google.com")
    context.google_page = GooglePage(context.driver)

@when('I search for "{search_term}"')
def step_impl(context, search_term):
    context.google_page.enter_search_term(search_term)
    context.google_page.submit_search()

@then("I should see search results")
def step_impl(context):
    assert context.google_page.is_results_page_displayed(), "Search results not displayed"
    context.driver.quit()