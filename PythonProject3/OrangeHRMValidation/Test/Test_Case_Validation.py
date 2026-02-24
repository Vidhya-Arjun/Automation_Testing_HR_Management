import pytest

from POM.Loginpage import LoginPage

@pytest.mark.smoke
def test_home_url_accessibility(driver,config):
    login = LoginPage(driver)
    assert driver.current_url.__contains__("https://opensource-demo.orangehrmlive.com")
    assert login.logo_check() is True

def test_validate_presence_of_login_field(driver,config):
    login = LoginPage(driver)
    assert login.input_field_validation("username") is True
    assert login.input_field_validation("password") is True
    assert login.input_field_validation("login_button") is True

def test_validate_forgot_password_functionality(driver,config):
    login = LoginPage(driver)
    assert login.forgot_password_link_functionality().__contains__("A reset password link has been sent to you via email")

def test_validate_main_menu_list(driver,config):
    login = LoginPage(driver)
    login.login_to_application(config["username"], config["password"])
    assert driver.current_url.__contains__("dashboard")
    testdata = login.get_main_menu_list()
    print("testdata", testdata)
    assert login.validate_main_menu_list() is True

def test_validate_new_user_creation(driver,config):
    login = LoginPage(driver)
    login.login_to_application(config["username"], config["password"])
    assert driver.current_url.__contains__("dashboard")
    login.navigate_to_user_management()
    login.click_add_user_button()
    login.add_user_role('ESS')
    login.enter_employee_name(config["employee_name"])
    login.enter_new_username(config["new_username"])
    login.enter_new_password(config["new_password"])
    login.confirm_new_password(config["new_password"])
    login.click_save_button()
    assert login.verify_user_creation(config["new_username"]) is True



