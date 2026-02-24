from selenium.webdriver.common.by import By

from POM.Baseclass import Base
class LoginPage(Base):

    USERNAMEINPUT =(By.XPATH,"//input[@placeholder='Enter your mail']")
    PASSWORDINPUT =(By.XPATH,"//input[@type='password']")
    LOGINBUTTON = (By.XPATH,"//button[@type='submit']")
    URLINPUT = "https://www.zenclass.in/"


    def __init__(self,driver,timeout=10):
        super().__init__(driver,timeout)
        self.driver = driver

    def open_url(self,URLINPUT):
        self.driver.get(URLINPUT)

    def get_username(self):
        return self.get_locator(self.USERNAMEINPUT)

    def get_password(self):
        return self.get_locator(self.PASSWORDINPUT)

    def set_username(self,username,):
        self.send_keys(username,"")