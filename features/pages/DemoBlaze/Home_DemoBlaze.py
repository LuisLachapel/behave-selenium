from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.Factory import Factory


class DemoBlaze:
    PRODUCT_CARD = '//div[@class="card-block"][.//a[normalize-space(text())="%s"] and .//h5[normalize-space(text())="%s"]]'
    CATEGORY = '//a[@id="itemc" and text()="%s"]'
    PRODUCT_PRICE = '//a[text()="%s"]/ancestor::div[@class="card-block"]/h5'
    PRODUCT_LINK = '//h4/a[text()="%s"]'
    ADD_TO_CART = (By.XPATH,'//a[@class="btn btn-success btn-lg"]')
    MENU_LINK = '//a[text()="%s"]'
    PRODUCT_PRICE_CART = '//td[text()="%s"]/following-sibling::td[text()="%s"]'
    BUY_BUTTON = '//button[text()="%s"]'
    FIELD_CHECKOUT = '//label[text()="%s"]/following-sibling::input'
    THANKS_MESSAGE = '//h2[text()="%s"]'

    @staticmethod
    def product_card(context, product_title, product_price):
        locator = (By.XPATH,DemoBlaze.PRODUCT_CARD % (product_title, product_price))
        element = Factory.findElement(context,locator,10)
        return element
    
    @staticmethod
    def category(context, category):
        locator = (By.XPATH, DemoBlaze.CATEGORY % category)
        element = Factory.findElement(context,locator,10)
        return element
    
    @staticmethod
    def search_product_price(context,product):
        locator = (By.XPATH,DemoBlaze.PRODUCT_PRICE % product)
        return Factory.findElement(context,locator,10)
    
    @staticmethod
    def product_link(context,product):
        locator = (By.XPATH, DemoBlaze.PRODUCT_LINK % product)
        return Factory.findElement(context,locator,10)
    
    @staticmethod
    def add_to_cart(context):
        return Factory.findElement(context,DemoBlaze.ADD_TO_CART,10)
    
    @staticmethod
    def alert(context,timeout=10):
        alert = Factory.alert(context, timeout)
        alert.accept()
    
    @staticmethod
    def menu_link(context, page):
        locator = (By.XPATH,DemoBlaze.MENU_LINK % page)
        return Factory.findElement(context, locator,10)
    
    @staticmethod
    def product_price_cart(context,product,price):
        locator = (By.XPATH,DemoBlaze.PRODUCT_PRICE_CART % (product,price))
        return Factory.findElement(context,locator,10)

    @staticmethod
    def placer_order_button(context,name):
        locator = (By.XPATH,DemoBlaze.BUY_BUTTON % name)
        return Factory.findElement(context, locator,10)

 
    @staticmethod
    def purchase_button(context,name):
        locator = (By.XPATH,DemoBlaze.BUY_BUTTON % name)
        return Factory.findElement(context, locator,10)
    
    @staticmethod
    def field_checkout(context,field):
        locator = (By.XPATH,DemoBlaze.FIELD_CHECKOUT % field)
        return Factory.findElement(context,locator,10)
    
    @staticmethod
    def thanks_message(context, message):
        locator = (By.XPATH,DemoBlaze.THANKS_MESSAGE % message)
        return Factory.findElement(context,locator,10)
        