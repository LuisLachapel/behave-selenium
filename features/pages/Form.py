from selenium.webdriver.common.by import By
from utils.Factory import Factory

class Form:
    #Los locators suelen guardarse como tuplas
    INPUT_NAME = (By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div[2]/textarea')
    HEADING = '//span[normalize-space()="%s"]' # %s es un marcador placeholder que se usa en Python para insertar texto dentro de una cadena.

    @staticmethod
    def input_name(context):
        element = Factory.findElement(context,Form.INPUT_NAME,10)
        return element

    @staticmethod
    def heading(context,text):
        locator = (By.XPATH, Form.HEADING % text) # Aqui se sustituye %s por el valor de text.
        element = Factory.findElement(context,locator,10)
        return element