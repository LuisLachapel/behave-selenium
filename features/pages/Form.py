from selenium.webdriver.common.by import By
from utils.Factory import Factory

class Form:
    #Los locators suelen guardarse como tuplas
    INPUT_NAME = (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div[2]/textarea')

    @staticmethod
    def input_name(context):
        element = Factory.findElement(context,Form.INPUT_NAME,10)
        return element
