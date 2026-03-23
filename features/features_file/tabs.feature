Feature: Tab test

    Background:
      Given Go to centyc "https://www.demoblaze.com/"
      When Open a new tab in "https://www.google.com"
      And Open a new tab in "https://centyc.cl/"


    @tab_test
    Scenario: Verify the tabs number    
     Then I confirm that there are "3" open tabs.

    @tab_test2
    Scenario: Verify the tab changes 
     Then I confirm that I can switch between open tabs


