import allure
from pages.main_page import MainPage
from data import EndUrls
from pages.login_page import LoginPage


class TestPasswordRecovery:
    @allure.title("Проверь кнопку 'Восстановить пароль'")
    @allure.description("Проверка перехода на страницу восстановления пароля по тапу на кнопку 'Восстановить пароль'",)
    def test_navigate_to_password_recovery(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_site()
        main_page.click_personal_account()

        login_page = LoginPage(driver)
        login_page.click_forgot_password_link()

        login_page.wait_for_url_contains("forgot-password")
        current_url = login_page.get_current_url()
        assert "forgot-password" in current_url

    @allure.title("Проверь кнопу 'Восстановить'")
    @allure.description("Проверка перехода на страницу восстановления пароля и ввода кода при вводе почты и тапе на кнопку «Восстановить»")
    def test_password_recovery_with_email(self, driver):
        forgot_password_page = LoginPage(driver)
        forgot_password_page.get(forgot_password_page.base_url + EndUrls.End_url_forgot_password)
        forgot_password_page.enter_email("test@example.com")
        forgot_password_page.click_reset_button()

        forgot_password_page.wait_for_url_contains("reset-password")