from selenium.webdriver.common.by import By
from utils.Factory import Factory

class Tienda:
    CATEGORIES = (By.XPATH,'//Aside[@id="woocommerce_product_categories-4"]//a')


    @staticmethod
    def categories(context):
        return Factory.find_Web_Element_List(context,Tienda.CATEGORIES,10)