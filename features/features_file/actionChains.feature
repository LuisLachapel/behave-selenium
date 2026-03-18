Feature: ActionChains test
  
  @test_dragAnDrop
  Scenario: Check the use of drag and drop 
    Given Go to the page "https://www.globalsqa.com/demo-site/draganddrop/"
    When drag the image "The peaks of High Tatras" to the trash
    Then I check that the image "The peaks of High Tatras" is in the trash