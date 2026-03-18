Feature: Js Examples

 @test_js
 Scenario: alert appearence validation
  Given Go to "https://www.google.com"
  And remove the button file
  Then I see the alert with the text "Hello Peter"