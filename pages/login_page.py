from .base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from data import URLs

class LoginPage(BasePage):
    def go_to_login_page(self):
        self.get(URLs.URL_login)

    def enter_email(self, email):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)

    def click_login_button(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    def login(self, email, password):
        self.go_to_login_page()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    def click_forgot_password_link(self):
        self.click_element(LoginPageLocators.FORGOT_PASSWORD_LINK)

    def wait_for_login_success(self):
        self.wait_for_url_to_be(URLs.URL_site)

    def enter_email(self, email):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)

    def click_reset_button(self):
        self.click_element(LoginPageLocators.RESET_BUTTON)

    def click_show_password_button(self):
        self.click_element(LoginPageLocators.SHOW_PASSWORD_BUTTON)

    def is_password_field_active(self):
        try:
            self.wait_for_element_visible(LoginPageLocators.ACTIVE_PASSWORD_FIELD, timeout=5)
            return True
        except:
            return False