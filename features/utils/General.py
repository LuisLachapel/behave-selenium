from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from typing import List
from selenium.webdriver.remote.webdriver import WebElement
import random

class GeneralUtilities:

    @staticmethod
    def enter_text_gradually(context, input,text):
        try:
            action = ActionChains(context.driver)
            action.click(input)
            for char in text:
                action.send_keys(char).pause(random.uniform(0.2,0.6))
            action.send_keys(Keys.TAB)
            action.perform()
        except Exception as e:
            assert False, f"Error ocurrido ingresando el texto en su campo {e}"

    @staticmethod
    def clear_text_gradually(context,input):
        try:
            action = ActionChains(context.driver)
            action.click(input)
            text = input.get_attribute("value")
            action.send_keys(Keys.END).perform()
            for _ in range(len(text)):
                action.send_keys(Keys.BACKSPACE).pause(random.uniform(0.2,0.6))
            action.perform()
        except Exception as e:
            assert False, f"Error ocurrido eliminando el texto en su campo {e}"

    @staticmethod
    def create_list_web_element_text(list: List[WebElement]):
        newList = []
        for webElement in list:
            elementText = webElement.text
            newList.append(elementText)
            
        return newList