Feature: Create Google Form

@google_form_outline
Scenario Outline: Validate the successful submission of the Form
    Given Go to the url "https://forms.gle/QvxAsPVGgAFegqTK9"
    And I select "<attendance>" 
    And I write "<name>"
    And I select the checkbox "<manner>"
    And I write the "<date>"
    And I Add a comment "<comment>"
    When I press "Enviar"
    Then I confirmed that the message was sent

    Examples:
    | name  |attendance  | date       | comment             |manner             |
    | Peter |Sí, asistiré| 03-11-2026 | Todos Pileros       |Sitio web          |
    | Harry |No podré ir | 04-12-2026 | Soy un pipero       |Amigo              |
    | Flash |Sí, asistiré| 06-11-2026 | Me cago en nintendo |Boletín informativo|