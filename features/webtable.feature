Feature: Dynamic Web Table Handling

  Scenario: Click on the action button for a specific employee
    Given I open the dynamic webtable page
    When I click the action button for "Emma"
    Then I should see the details page for "Emma"
