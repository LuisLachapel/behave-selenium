Feature: Create Google Form

@google_form
Scenario: Validate the successful submission of the Form
    Given Go to the url "https://forms.gle/QvxAsPVGgAFegqTK9"
    And I select "Sí, asistiré"
    And I write "Yo"
    And I select de checkbox "Sitio web"
    And I select the date
    And I Add a comment "Todos piperos"
    When I press "Enviar"
    Then I confirmed that the message was sent