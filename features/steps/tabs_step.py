from behave import given,when, then, step
from time import sleep


@given(u'Go to centyc "{url}"')
def step_impl(context, url):
    context.driver.get(url)

@when(u'Open a new tab in "{url}"')
def step_impl(context, url):
    context.driver.execute_script(f"window.open('{url}','_blank');")
    


@then(u'I confirm that there are "{number}" open tabs.')
def step_impl(context, number):
    opened_tabs = len(context.driver.window_handles)
    assert opened_tabs == int(number), f"Se esperaban {number} pero solo hay {opened_tabs}"



@then(u'I confirm that I can switch between open tabs')
def step_impl(context):
    tabs = context.driver.window_handles
    for tab in tabs:
        context.driver.switch_to.window(tab)
        