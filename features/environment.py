from selenium import webdriver


def start_driver(context):
    print('-----------starting webdriver----------------')
    context.driver = webdriver.Edge()
    context.driver.maximize_window()

def quit_driver(context):
    if context.driver:
        context.driver.quit()

def before_all(context):
    print('initial call')
    start_driver(context)

def after_all(context):
    quit_driver(context)
    