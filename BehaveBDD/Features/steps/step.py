import time

from behave import *

from behave.api.pending_step import StepNotImplementedError
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

@given(u'Launch home page')
def launch_browser(context):
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    context.driver = webdriver.Chrome(service=service, options=options)

@when(u'open orange hrm homepage')
def open_url(context):
    context.driver.get(u"https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    WebDriverWait(context.driver, 10).until(EC.presence_of_element_located(By.XPATH,"//img[@alt='company-branding']"))

@then(u'verify logo is present')
def verify_logo(context):
    pass

@then(u'close the browser')
def browser_close(context):
    context.driver.quit()