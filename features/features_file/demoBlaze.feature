Feature: DemBlaze test

    @demoblazeTest
    Scenario Outline: verify that the categories exist
        Given go to the page demo blaze "https://www.demoblaze.com/"
        Then search the "<categories>"


    Examples:
    |categories|
    |Phones    |
    |Laptops   |
    |Monitors  |


    @demoblazeTest2
    Scenario Outline: Verify that the shopping cart displays the correct values
        Given go to the page demo blaze "https://www.demoblaze.com/"
        And get the price of the "<product>"
        And go to the page of the "<product>"
        And press the button Add to cart
        When close the notification alert
        And go to session "Cart"
        And verify the price of the "<product>" is correct
        And press the button "Place Order"
        When I enter the purchase details
         |field       |data    |
         |Name:       |Peter   |
         |Country:    |Usa     |
         |City:       |New York|
         |Credit card:|4587    |
         |Month:      |5       |
         |Year:       |2000    |
        And press the "Purchase" button
        Then verify the message "Thank you for your purchase!"



    Examples:
    |product            |
    |Samsung galaxy s6  |
    |Nokia lumia 1520   |
    |Nexus 6            |
    |Iphone 6 32gb      |
    |Samsung galaxy s7  |

    @demoblazeTest3
    Scenario: Validate image download
        Given go to the page demo blaze "https://www.demoblaze.com/"
        And download the image

