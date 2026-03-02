from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep

class google_test_step:
   @given(u'Go to url "{url}"')
   def step_impl(context,url):
      context.driver.get(url)
 

   @when(u'Enter in the search field "{search}"')
   def step_impl(context,search):
      input = context.driver.find_element(By.NAME, 'q')
      input.send_keys(search)
      sleep(3)

   @then(u'I press search')
   def step_impl(context):
      input = context.driver.find_element(By.NAME, 'q')
      input.send_keys(Keys.ENTER)
      sleep(3)
   

