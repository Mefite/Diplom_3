import allure
from pages.orders_feed_page import OrderFeedPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage

class TestOrderFeed:
    @allure.title('Появление всплывающего окна с деталями заказа')
    @allure.description('Проверка открытия всплывающего окна с деталями заказа при тапе на заказ')
    def test_order_modal_opening(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.get(order_feed_page.base_url + "/feed")
        order_feed_page.click_order()
        
        assert order_feed_page.is_order_popup_visible()


    @allure.title('Заказы пользователя отображаются в Ленте заказов')
    @allure.description('Проверка отображения заказов пользователя на странице «Лента заказов»')
    def test_user_orders_in_feed(self, logged_in_user):
        driver, email, password, name, token = logged_in_user

        main_page = MainPage(driver)
        main_page.click_personal_account()

        profile_page = ProfilePage(driver)
        profile_page.click_order_history_link()

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.get(order_feed_page.base_url + "/feed")
        feed_orders_count = order_feed_page.get_order_count()

        assert feed_orders_count > 0


    @allure.title("При создании нового заказа счётчик 'Выполнено за всё время' увеличивается")
    @allure.description("Проверка увеличение счетчика 'Выполнено за всё время' после создания заказа")
    def test_total_orders_counter_increase(self, logged_in_user):
        driver, email, password, name, token = logged_in_user

        main_page = MainPage(driver)
        main_page.click_personal_account()

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.get(order_feed_page.base_url + "/feed")
        initial_total = order_feed_page.get_total_orders_count()

        order_feed_page.create_order_and_get_number()

        order_feed_page.get(order_feed_page.base_url + "/feed")
        new_total = order_feed_page.get_total_orders_count()

        assert new_total > initial_total


    @allure.title("При создании нового заказа счётчик 'Выполнено за сегодня' увеличивается")
    @allure.description("Проверка увеличение счетчика 'Выполнено за сегодня' после создания заказа")
    def test_today_orders_counter_increase(self, logged_in_user):
        driver, email, password, name, token = logged_in_user

        main_page = MainPage(driver)
        main_page.click_personal_account()

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.get(order_feed_page.base_url + "/feed")
        initial_today = order_feed_page.get_today_orders_count()

        order_feed_page.create_order_and_get_number()

        order_feed_page.get(order_feed_page.base_url + "/feed")
        new_today = order_feed_page.get_today_orders_count()

        assert new_today > initial_today


    @allure.title("Отображение нового заказа в разделе 'В работе'")
    @allure.description("Проверка отображения номера заказа в блоке 'В работе' после оформелния")

    def test_total_orders_counter(self, logged_in_user):
        driver, email, password, name, token = logged_in_user

        main_page = MainPage(driver)
        main_page.click_personal_account()

        order_feed_page = OrderFeedPage(driver)
        order_feed_page.get(order_feed_page.base_url + "/feed")

        order_feed_page.create_order_and_get_number()
        
        order_feed_page.get(order_feed_page.base_url + "/feed")
        new_total = order_feed_page.get_total_orders_count()

        in_progress_orders = order_feed_page.get_in_progress_orders()

        assert new_total == in_progress_orders
    


        
