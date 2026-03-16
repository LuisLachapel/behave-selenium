from behave import given, when, then
from pages.DemoBlaze import Home_DemoBlaze


@given(u'go to demo blaze "{url}"')
def step_impl(context,url):
    context.driver.get(url)

@then(u'I verify that the products and their price are correct')
def step_impl(context):
    for row in context.table:
        product = row['product']
        price = row['price']
        assert Home_DemoBlaze.DemoBlaze.product_card(context,product,price).is_displayed(), f'the product {product} not found'