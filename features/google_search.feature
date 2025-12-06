Feature: Google Search Functionality

  Scenario: Search for a term on Google
    Given I open the Google homepage
    When I search for "Selenium Python"
    Then I should see search results