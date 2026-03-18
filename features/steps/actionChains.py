from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.GlobalSQA import page_DragAndDrop as Drag
from time import sleep


class actionChains:

    @given(u'Go to the page "{url}"')
    def step_impl(context, url):
        context.driver.get(url)

    @when(u'drag the image "{image}" to the trash')
    def step_impl(context,image):
        iframe = Drag.Page_DragAndDrop.iframe(context)
        context.driver.switch_to.frame(iframe)

        imageObj = Drag.Page_DragAndDrop.image_field(context,image)
        trash = Drag.Page_DragAndDrop.trash_field(context)

        actions = ActionChains(context.driver)
        actions.drag_and_drop(imageObj,trash).perform()

    
    @then(u'I check that the image "{image}" is in the trash')
    def step_impl(context,image):
        sleep(3)
        trash = Drag.Page_DragAndDrop.trash_with_element(context,image)
        assert trash.is_displayed(), "the image isn't in the trash"

    


