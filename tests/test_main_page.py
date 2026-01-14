import allure
from pages.main_page import MainPage


class TestMainPage:
    @allure.title('Переход по клику на "Конструктор"')
    @allure.description('Проверка, что при тапе накнопку "Конструктор" происходит переход в раздел "Конструктор"')
    def test_navigate_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_site()
        main_page.click_constructor()

        assert main_page.is_constructor_visible()


    @allure.title('Переход по клику на "Лента заказов"')
    @allure.description('Проверка, что при тапе накнопку "Лента заказов" происходит переход в раздел "Лента заказов"')
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_site()
        main_page.click_order_feed()

        assert main_page.is_order_feed_visible()

    @allure.title("Тап на ингредиент открывает всплывающее окно с деталями")
    @allure.description('Проверка, что при тапе на ингредиент открываетя окно с деталями ингридиента')
    def test_ingredient_modal_opening(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_site()
        main_page.click_ingredient()

        assert main_page.is_popup_visible()

    @allure.title('Закрытие всплывающего окна с деталями ингридиента')
    @allure.description('Проверка закрытия всплывающего окна тапом по крестику')
    def test_ingredient_modal_closing(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_site()
        main_page.click_ingredient()
        main_page.close_popup()

        main_page.wait_for_popup_closed()

        assert not main_page.is_popup_visible()

    @allure.title('Увеличение счетчика ингридиента')
    @allure.description('Проверка увеличения каунтера ингредиента при добавлении ингредиента в заказ')
    def test_ingredient_counter_increase(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_site()

        initial_count = main_page.get_ingredient_counter()
        main_page.add_ingredients_to_order()
        new_count = main_page.get_ingredient_counter()

        assert new_count > initial_count

    @allure.title('Оформление заказа залогиненным пользователем')
    @allure.description('Проверка возможности офофрмить заказ залогиненным пользователем')
    def test_order_creation_by_logged_in_user(self, logged_in_user):
        driver, email, password, name, token = logged_in_user

        main_page = MainPage(driver)
        main_page.add_ingredients_to_order()
        main_page.click_order_button()

        assert main_page.is_order_popup_visible()