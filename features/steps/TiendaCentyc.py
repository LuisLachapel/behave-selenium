from behave import given, when, then
from pages.Centy.Tienda import Tienda
from utils.General import GeneralUtilities
from time import sleep


@given(u'Go to the Centyc web "{url}"')
def step_impl(context,url):
    context.driver.get(url)

@when(u'Get the category list')
def step_impl(context):
   context.categoryList = GeneralUtilities.create_list_web_element_text(Tienda.categories(context))
    
    
    

    

@then(u'Validate the category list')
def step_impl(context):
    for row in context.table:
        if row['category'] not in context.categoryList:
            assert False, f"La categoria {row['category']} no esta en la web"