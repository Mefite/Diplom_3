import allure
from .base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from data import URLs


class LoginPage(BasePage):
    @allure.step("Открыть страницу авторизации")
    def go_to_login_page(self):
        self.get(URLs.URL_login)

    @allure.step("Ввести почту")
    def enter_email(self, email):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести почту")
    def enter_password(self, password):
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Нажать кнопку 'Войти'")
    def click_login_button(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    
    @allure.step("Авторизоваться")
    def login(self, email, password):
        self.go_to_login_page()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    @allure.step("Нажать кнопку 'Восстановить пароль'")
    def click_forgot_password_link(self):
        self.click_element(LoginPageLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Подождать загрузки страницы")
    def wait_for_login_success(self):
        self.wait_for_url_to_be(URLs.URL_site)

    @allure.step("Ввести почту")
    def enter_email(self, email):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Нажать кнопку 'Восстановить'")
    def click_reset_button(self):
        self.click_element(LoginPageLocators.RESET_BUTTON)

    @allure.step("Нажать кнопку отображения пароля")
    def click_show_password_button(self):
        self.click_element(LoginPageLocators.SHOW_PASSWORD_BUTTON)

    @allure.step("Проверить подсветку поля ввода")
    def is_password_field_active(self):
        try:
            self.wait_for_element_visible(LoginPageLocators.ACTIVE_PASSWORD_FIELD, timeout=5)
            return True
        except:
            return False