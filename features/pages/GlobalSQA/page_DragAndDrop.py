from selenium.webdriver.common.by import By
from utils.Factory import Factory

class Page_DragAndDrop:
    IMAGE = '//li/img[@alt="%s"]'
    TRASH = (By.ID,'trash')
    IFRAME = (By.XPATH, '//div[@rel-title="Photo Manager"]//iframe[@class="demo-frame"]')
    TRASH_WITH_ELEMENT = '//div[@id="trash"]//li//img[@alt="%s"]'


    @staticmethod
    def image_field(context, image):
        image_element = (By.XPATH,Page_DragAndDrop.IMAGE % image)
        return Factory.findElement(context,image_element,10)
    
    @staticmethod
    def trash_field(context):
        return Factory.findElement(context,Page_DragAndDrop.TRASH,10)
    
    @staticmethod
    def iframe(context):
        return Factory.findElement(context,Page_DragAndDrop.IFRAME,10)
    
    @staticmethod
    def trash_with_element(context,image):
        trash_element = (By.XPATH, Page_DragAndDrop.TRASH_WITH_ELEMENT % image)
        return Factory.findElement(context,trash_element,10)
        