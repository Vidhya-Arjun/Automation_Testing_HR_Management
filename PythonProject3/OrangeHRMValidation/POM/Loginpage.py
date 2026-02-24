from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from POM.BasePage import BasePage
from utils import logger

log = logger.get_logger()

class LoginPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    username_name     = "username"
    password_name = "password"
    login_button_xpath = "//button[@type='submit']"
    Logo_check_xpath = "//div[@class='orangehrm-login-branding']"
    forgot_password_link_xpath = "//div[contains(@class,'login-forgot')]/p"
    username_locator_on_forgotpass_xpath = "//input[@name='username']"
    reset_password_button_xpath = "//div[@class='orangehrm-forgot-password-button-container']/button[@type='submit']"
    password_reset_confirmation_url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/sendPasswordReset"
    password_reset_message_xpath = "(//p[@class='oxd-text oxd-text--p'])[1]"
    mainmenu_toggle_button_xpath = "//div[@id='app']//button[@type='button' and @role='none']"
    mainmenu_list_xpath = "//ul[ @class ='oxd-main-menu']//span"
    mainmenu_item_xpath = "//ul[@class='oxd-main-menu']//span[normalize-space()='{}']"
    add_user_button_xpath = "//i[contains(@class,'oxd-button-icon')]"
    add_user_form_xpath = "//h6[normalize-space()='Add User']"
    role_dropdown_xpath = "//label[text()='User Role']/following-sibling::div//i"
    role_option_xpath = "//div[@role='option']//span[text()='{}']"
    employee_name_input_xpath = "//input[contains(@placeholder,'Type for hints')]"

    def enter_username(self, username):
        self.type_text("username_name", self.username_name, username)

    def enter_password(self, password):
        self.type_text("username_name", self.password_name, password)

    def click_login_btn(self):
        self.click_element("login_btn_xpath", self.login_button_xpath)

    def logo_check(self):
        return self.is_element_visible("logo_check_xpath", self.Logo_check_xpath)

    def input_field_validation(self, field_name):
        if field_name == "username":
            return (self.is_element_visible("username_name", self.username_name)
                    and
                    self.is_element_enabled("username_name", self.username_name))
        elif field_name == "password":
            return (self.is_element_visible("password_name", self.password_name)
                    and
                    self.is_element_enabled("password_name", self.password_name))
        elif field_name == "login_button":
            return (self.is_element_visible("login_btn_xpath", self.login_button_xpath)
                    and
                  self.is_element_enabled("login_btn_xpath", self.login_button_xpath))
        else:
            log.error(f"Invalid field name: {field_name}")
            return False

    def login_to_application(self, username, password):
        log.info("logging in with username: {} and password: {}".format(username, password))
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_btn()
        self.wait.until(EC.url_contains("dashboard"))

    def forgot_password_link_functionality(self):
        self.click_element("forgot_password_link_xpath", self.forgot_password_link_xpath)
        self.type_text("username_locator_on_forgotpass_xpath", self.username_locator_on_forgotpass_xpath, "vidhi")
        self.click_element("reset_password_button_xpath", self.reset_password_button_xpath)
        self.wait.until(EC.url_to_be(self.password_reset_confirmation_url))
        return self.retrieve_element_text("password_reset_message_xpath",self.password_reset_message_xpath)

    def get_main_menu_list(self):
        main_menu_elements = self.wait.until(EC.visibility_of_all_elements_located((By.XPATH, self.mainmenu_list_xpath)))
        main_menu_items = [element.text for element in main_menu_elements]
        return main_menu_items

    def validate_main_menu_list(self):

        main_menu_items = self.get_main_menu_list()

        for item in main_menu_items:
            log.info(f"Main menu item: {item}")
            final_mainmenu_item_xpath = self.mainmenu_item_xpath.format(item)
            if (self.is_element_visible("mainmenu_item_xpath", final_mainmenu_item_xpath)
                    and self.is_element_enabled("mainmenu_item_xpath", final_mainmenu_item_xpath)):
                log.info(f"Main menu item '{item}' is visible.")
            else:
                log.error(f"Main menu item '{item}' is not visible.")
                return False

        return True

    def navigate_to_user_management(self):
        log.info("Navigating to user management page")
        self.click_element("mainmenu_item_xpath", self.mainmenu_item_xpath.format("Admin"))
        self.wait.until(EC.url_contains("admin/viewSystemUsers"))

    def click_add_user_button(self):
        log.info("Clicking add user button")
        self.click_element("add_user_button_xpath", self.add_user_button_xpath)
        self.wait.until(EC.visibility_of_element_located(self.get_element("add_user_button_xpath",self.add_user_button_xpath)))

    def add_user_role(self, role):
        log.info(f"Selecting user role: {role}")
        self.click_element("role_dropdown_xpath", self.role_dropdown_xpath)
        self.click_element("role_option_xpath", self.role_option_xpath.format(role))

    def enter_employee_name(self,  employee_name):
        log.info(f"Entering employee name: {employee_name}")
        self.type_text("employee_name_input_xpath", self.employee_name_input_xpath, employee_name)
        self.wait.until(EC.visibility_of_element_located((By.XPATH, f"//div[@role='option']//span[text()='{employee_name}']")))
        self.click_element("employee_name_option_xpath", f"//div[@role='option']//span[text()='{employee_name}']")

    def enter_new_username(self,  new_username):
        log.info(f"Entering new username: {new_username}")
        self.type_text("new_username_input_xpath", "//label[text()='Username']/following-sibling::div/input", new_username)

    def enter_new_password(self, new_password):
        log.info("Entering new password")
        self.type_text("new_password_input_xpath", "//label[text()='Password']/following-sibling::div/input", new_password)

    def confirm_new_password(self,  new_password):
        log.info("Confirming new password")
        self.type_text("confirm_new_password_input_xpath", "//label[text()='Confirm Password']/following-sibling::div/input", new_password)
    def click_save_button(self):
        log.info("Clicking save button")
        self.click_element("save_button_xpath", "//button[@type='submit']")
        self.wait.until(EC.invisibility_of_element_located((By.XPATH, self.add_user_form_xpath)))

    def verify_user_creation(self, new_username):
        log.info(f"Verifying user creation for username: {new_username}")
        search_input_xpath = "//div[@class='oxd-table-filter']//input[@placeholder='Type for hints...']"
        self.type_text("search_input_xpath", search_input_xpath, new_username)
        self.wait.until(EC.text_to_be_present_in_element((By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']//div[@role='cell'][2]"), new_username))
        return self.retrieve_element_text("created_username_xpath", "//div[@class='oxd-table-body']//div[@role='row']//div[@role='cell'][2]") == new_username