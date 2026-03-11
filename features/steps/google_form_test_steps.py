from behave import given,then, when
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
from behave.api.pending_step import StepNotImplementedError

@given(u'Go to the url "{url}"')
def step_impl(context,url):
    context.driver.get(url)
    sleep(3)


@given(u'I select "{selection}"')
def step_impl(context,selection):
   radio_button = context.driver.find_element(By.XPATH, f'//div[@role="radio" and @aria-label="{selection}"]')
   radio_button.click()
   sleep(3)


@given(u'I write "{name}"')
def step_impl(context, name):
   input = context.driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div[2]/textarea')
   input.send_keys(name)
   sleep(3)

@given(u'I select de checkbox "{selection}"')
def step_impl(context,selection):
    checkbox = context.driver.find_element(By.XPATH,f'//div[@role="checkbox" and @aria-label="{selection}"]')
    checkbox.click()
    sleep(3)
    


@given(u'I select the date')
def step_impl(context):
    input = context.driver.find_element(By.XPATH, f'//input[@type="date"]')
    input.send_keys("26-03-2026")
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
