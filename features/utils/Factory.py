from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException


class Factory:

    @staticmethod
    def findElement(context, element, max_wait_time):
        try:
           web_element = WebDriverWait(context.driver, max_wait_time).until(
                EC.visibility_of_element_located(element) #Espera hasta que el elemento sea visible
            )
           
           return web_element

            

        except TimeoutException:
            #si pasa del tiempo de espera lanza el assert
            assert False, f"Element not visible: {element}"

        except NoSuchElementException:
            assert False, f"Element not found {element}"
    

    @staticmethod
    def find_Web_Element_List(context, element, max_wait_time):
        try:
            elements = WebDriverWait(context.driver,max_wait_time).until(
                EC.presence_of_all_elements_located(element)
            )
            return elements
        except TimeoutException :
            assert False, f"The element list is empty: {elements}"
    
    
    @staticmethod
    def alert(context, timeout=10):
        wait = WebDriverWait(context.driver,timeout)
        alert = wait.until(EC.alert_is_present())
        return alert