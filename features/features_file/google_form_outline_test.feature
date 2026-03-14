Feature: Create Google Form

@google_form_outline
Scenario Outline: Validate the successful submission of the Form
    Given Go to the url "https://forms.gle/QvxAsPVGgAFegqTK9"
    And I select "Sí, asistiré"
    And I write "<name>"
    And I select de checkbox "Sitio web"
    And I write the "<date>"
    And I Add a comment "<comment>"
    When I press "Enviar"
    Then I confirmed that the message was sent

    Examples:
    | name  | date       | comment             |
    | Peter | 03-11-2026 | Todos Pileros       |
    | Harry | 04-12-2026 | Soy un pipero       |
    | Flash | 06-11-2026 | Me cago en nintendo |