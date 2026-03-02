Feature: inital test google

@test1
Scenario: Visit Google
    Given Go to url "https://www.google.com"
    When Enter in the search field "Hello Peter"
    Then I press search