
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


def test_login():
    driver = webdriver.Chrome()

    driver.get("https://opensource-demo.orangehrmlive.com/")
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)
    wait.until(expected_conditions.url_contains("https://opensource-demo.orangehrmlive.com/"))
    logocheck = wait.until(
        expected_conditions.presence_of_element_located((By.XPATH, "//div[@class='orangehrm-login-branding']")))
    assert logocheck.is_displayed()
    driver.quit()
