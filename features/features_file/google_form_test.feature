Feature: Create Google Form

@google_form
Scenario: Validate the successful submission of the Form
    Given Go to the url "https://forms.gle/QvxAsPVGgAFegqTK9"
    And I check if the fields exist
     |fields                            |
     |¿Puedes asistir?                  |
     |¿Quiénes asistirán?               |
     |¿Cómo te enteraste de este evento?|
     |Elige la fecha                    |
     |Comentarios o preguntas           |

    And I select "Sí, asistiré"
    And I write "Yo"
    And I select the checkbox "Sitio web"
    And I select the "05-06-2026"
    And I Add a comment "Todos piperos"
    When I press "Enviar"
    Then I confirmed that the message was sent


    
@google_form_test2
Scenario: delete the error message in the field
  Given Go to the url "https://forms.gle/QvxAsPVGgAFegqTK9"
  And I check if the fields exist
     |fields                            |
     |¿Quiénes asistirán?               |
  And enter the text "Hola Pedro"
  And clear the entered text
  Then enter the text "Hola Peter"


