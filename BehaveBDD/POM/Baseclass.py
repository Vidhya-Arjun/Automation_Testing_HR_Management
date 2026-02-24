import pytest
from selenium.common import TimeoutException, ElementNotVisibleException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class Base(object):
    def __init__(self, driver,timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
    def get_locator(self,locator):
        try:
            self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException as ex:
            pytest.fail("Time Out Exception")

    def send_keys(self,locator,value="",field=""):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            element.clear()
            element.send_keys(value)
            print("entered the value in"+field)
        except ElementNotVisibleException as ex:
            pytest.fail("Element not visible")

    def get_text(self,locator,field=""):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            value=element.text
            print(value,+" is got as a text")
            return value
        except ElementNotVisibleException as ex:
            pytest.fail("Element not visible")

    def find_all_elements(self, xpath, field=""):

        try:
            return self.driver.find_elements(By.XPATH, xpath)
        except Exception as ex:
            print("There is issue in getting all "+ field+str(ex))
            return []

    def wait_until_element_visible(self,locator):
        try:
            self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException as ex:
            pytest.fail("Time Out Exception")


