from selenium.webdriver.common.by import By
from utils.Factory import Factory


class DemoBlaze:
    PRODUCT_CARD = '//div[@class="card-block"][.//a[normalize-space(text())="%s"] and .//h5[normalize-space(text())="%s"]]'


    @staticmethod
    def product_card(context, product_title, product_price):
        locator = (By.XPATH,DemoBlaze.PRODUCT_CARD % (product_title, product_price))
        element = Factory.findElement(context,locator,10)
        return element