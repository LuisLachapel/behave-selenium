Feature: Centyc Test

    @CentycTest
    Scenario: Validate product category
        Given Go to the Centyc web "https://tiendaqa.centyc.cl/"
        When Get the category list
        Then Validate the category list
          |category   |
          |Apocalipsis|
          |Juegos     |
          |Peliculas  |
          |Seguridad  |
          |Técnologia |