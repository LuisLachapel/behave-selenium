from behave import given,then, when, step
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from utils.General import GeneralUtilities
from time import sleep
from pages.Form import Form


@given(u'Go to the url "{url}"')
def step_impl(context,url):
    context.driver.get(url)
    


@given(u'I select "{selection}"')
def step_impl(context,selection):
   radio_button = context.driver.find_element(By.XPATH, f'//div[@role="radio" and @aria-label="{selection}"]')
   radio_button.click()
   sleep(3)

@given(u'I check if the fields exist')
def step_impl(context):
    for row in context.table:
        field = row['fields']
        assert Form.heading(context,field).is_displayed(), f"the field {field} not found"



@given(u'I write "{name}"')
def step_impl(context, name):
   Form.input_name(context).send_keys(name) #Uso de POM y Factory

@given(u'I select the checkbox "{selection}"')
def step_impl(context,selection):
    checkbox = context.driver.find_element(By.XPATH,f'//div[@role="checkbox" and @aria-label="{selection}"]')
    checkbox.click()
    sleep(3)
    


@given(u'I select the "{date}"')
def step_impl(context,date):
    input = context.driver.find_element(By.XPATH, f'//input[@type="date"]')
    input.send_keys(date)
    sleep(3)


@given(u'I Add a comment "{comment}"')
def step_impl(context, comment):
    input = context.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[5]/div/div/div[2]/div/div[1]/div[2]/textarea')
    input.send_keys(comment)
    sleep(3)

@when(u'I press "Enviar"')
def step_impl(context):
    button = context.driver.find_element(By.XPATH, f'//div[@role="button" and @aria-label="Submit"]')
    button.click()
    sleep(3)


@then(u'I confirmed that the message was sent')
def step_impl(context):
    pass


#@google_form_test2
@step(u'enter the text "{text}"')
def step_impl(context,text):
    Form.input_name(context).send_keys(text)
    

@step(u'clear the entered text')
def step_impl(context):
    input = Form.input_name(context)
    GeneralUtilities.clear_text_gradually(context,input)

@then(u'enter the text "{text}"')
def step_impl(context, text):
    Form.input_name(context).send_keys(text)
    