from selenium import webdriver
from time import sleep


class TestSelenium1:
    driver = webdriver.Edge()
    url = 'https://www.youtube.com/'
    driver.get('https://www.youtube.com/')
    sleep(3)
    driver.quit()