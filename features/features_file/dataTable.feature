Feature: Data Table Test

@dataTable1
Scenario: verify product amounts
    Given go to demo blaze "https://www.demoblaze.com/"
    Then I verify that the products and their price are correct
        |product            |price|
        |Samsung galaxy s6  |$360 |
        |Nokia lumia 1520   |$820 |
        |Nexus 6            |$650 |
        |Samsung galaxy s7  |$800 |
