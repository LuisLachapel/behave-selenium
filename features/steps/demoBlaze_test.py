from pages.DemoBlaze.Home_DemoBlaze import DemoBlaze
from behave import given, then, when, step
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from time import sleep
from datetime import date

import pyautogui
import os 

#@demoblazeTest
@given(u'go to the page demo blaze "{url}"')
def step_impl(context, url):
    context.driver.get(url)


@then(u'search the "{categories}"')
def step_impl(context,categories):
    category = DemoBlaze.category(context,categories)
    assert category.is_displayed(), f"the category, {category} not found"


#@demoblazeTest2
@given(u'get the price of the "{product}"')
def step_impl(context, product):
    priceElement = DemoBlaze.search_product_price(context,product)
    priceText = priceElement.text
    price = priceText.replace('$','')
    context.price = price
    
    
    
    
@given(u'go to the page of the "{product}"')
def step_impl(context,product):
    DemoBlaze.product_link(context,product).click()
    sleep(2)
    
@given(u'press the button Add to cart')
def step_impl(context):
    DemoBlaze.add_to_cart(context).click()
    
    
    
@step(u'close the notification alert')
def step_impl(context):
    DemoBlaze.alert(context,10)
     
    
@step(u'go to session "{page}"')
def step_impl(context,page):
    DemoBlaze.menu_link(context,page).click()
    
    
@step(u'verify the price of the "{product}" is correct')
def step_impl(context, product):
    price = context.price
    assert DemoBlaze.product_price_cart(context,product,price), f"The product {product} with the price {price} not found"

@step(u'press the button "{button}"')
def step_impl(context,button):
    DemoBlaze.placer_order_button(context, button).click()

@when(u'I enter the purchase details')
def step_impl(context):
    for row in context.table:
        field = row['field']
        data = row['data']
        input = DemoBlaze.field_checkout(context,field)
        actions = ActionChains(context.driver)
        actions.click(input)
        for char in data:
            actions.send_keys(char).pause(0.2)
            actions.perform()
        



@step(u'press the "{button}" button')
def step_impl(context,button):
    DemoBlaze.placer_order_button(context, button).click()

@then(u'verify the message "{message}"')
def step_impl(context,message):
    assert DemoBlaze.thanks_message(context,message).is_displayed(), f"the message is not displayed"


#@demoblazeTest3
@step(u'download the image')
def step_impl(context):
    img = context.driver.find_element(By.XPATH,'//div[contains(@class,"carousel-item active")]//img')
    action = ActionChains(context.driver)
    action.context_click(img).perform()
    pyautogui.press('down',presses=2)
    pyautogui.press('enter')
    path = os.path.join(os.getcwd(),'downloads')
    pyautogui.typewrite(os.path.join(path, 'img_' + date.today().strftime("%Y%m%d") + '.jpg'))
    sleep(2)
    pyautogui.press('enter')
    