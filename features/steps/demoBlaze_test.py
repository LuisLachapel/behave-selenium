from pages.DemoBlaze.Home_DemoBlaze import DemoBlaze
from behave import given, then, when, step
from time import sleep

@given(u'go to the page demo blaze "{url}"')
def step_impl(context, url):
    context.driver.get(url)

"""
@then(u'search the "{categories}"')
def step_impl(context,categories):
    category = DemoBlaze.category(context,categories)
    assert category.is_displayed(), f"the category, {category} not found"

"""    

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
    pass

@step(u'press the "{button}" button')
def step_impl(context,button):
    DemoBlaze.placer_order_button(context, button).click()

@then(u'verify the message "Thank you for your purchase!"')
def step_impl(context):
    pass