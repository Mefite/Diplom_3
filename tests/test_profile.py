import allure
from pages.main_page import MainPage
from pages.profile_page import ProfilePage


class TestProfile:
    @allure.title('Переход в "Личный кабинет"')
    @allure.description('Проверка перехода на страницу личного кабинета по тапу на кнопку "Личный кабинет"')
    def test_navigate_to_personal_account(self, logged_in_user):
        driver, email, password, name, token = logged_in_user

        main_page = MainPage(driver)
        main_page.click_personal_account()

        main_page.wait_for_url_contains("account")
        current_url = main_page.get_current_url()
        assert "account" in current_url

    @allure.title('Переход в раздел "История заказов"')
    @allure.description('Проверка перехода в раздел истории заказов по тапу на кнопку "История заказов"')
    def test_navigate_to_order_history(self, logged_in_user):
        driver, email, password, name, token = logged_in_user

        main_page = MainPage(driver)
        main_page.click_personal_account()

        profile_page = ProfilePage(driver)
        profile_page.click_order_history()

        profile_page.wait_for_url_contains("order-history")

        current_url = profile_page.get_current_url()
        assert "order-history" in current_url

    @allure.title('Выход из аккаунта')
    @allure.description('Проверка перехода на страницу регистрации по тапу на кнопку "Выход"')
    def test_logout(self, logged_in_user):
        driver, email, password, name, token = logged_in_user

        main_page = MainPage(driver)
        main_page.click_personal_account()

        profile_page = ProfilePage(driver)
        profile_page.click_logout_button()

        profile_page.wait_for_url_contains("login")
        current_url = profile_page.get_current_url()
        assert "login" in current_url