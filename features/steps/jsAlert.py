from behave import given, then
from time import sleep
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class jsAlert:

    @given(u'Go to "{url}"')
    def step_impl(context, url):
        context.driver.get(url)

    @given(u'remove the button file')
    def step_impl(context):
        button = context.driver.find_element(By.XPATH, '(//button[@type="button" ])[1]')
        script = f'arguments[0].remove();'
        context.driver.execute_script(script,button)

    @then(u'I see the alert with the text "{message}"')
    def step_impl(context,message):
        script = f"alert('{message}');"
        context.driver.execute_script(script)
        sleep(3)
        