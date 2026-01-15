import allure
from .base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from pages.main_page import MainPage


class OrderFeedPage(BasePage):
    @allure.step("Нажать заказ")
    def click_order(self, index=0):
        orders = self.find_elements(OrderFeedLocators.ORDER_ITEMS)
        orders[index].click()

    @allure.step("Проверить отображение деталей закааа")
    def is_order_popup_visible(self):
        try:
            self.wait_for_element_visible(OrderFeedLocators.ORDER_POPUP, timeout=10)
            return True
        except:
            return False
        
    @allure.step("Проверить отображение номера заказа")
    def get_order_count(self):
        orders = self.find_elements(OrderFeedLocators.ORDER_ITEMS)
        return len(orders)
    
    @allure.step("Проверить общее количество заказов")
    def get_total_orders_count(self):
        element = self.find_element(OrderFeedLocators.TOTAL_ORDERS_COUNT)
        return int(element.text)

    @allure.step("Проверить количество заказов за сегодня")
    def get_today_orders_count(self):
        element = self.find_element(OrderFeedLocators.TODAY_ORDERS_COUNT)
        return int(element.text)

    @allure.step("Проверить номер заказов в разделе 'В работе'")
    def get_in_progress_orders(self):
        element = self.wait_for_element_visible(OrderFeedLocators.IN_PROGRESS_ORDERS)
        return int(element.text)

    @allure.step("Проверить получение номера заказа")
    def create_order_and_get_number(self):
        main_page = MainPage(self.driver)
        main_page.go_to_site()
        main_page.add_ingredients_to_order()
        main_page.click_order_button()

        order_number = main_page.get_order_number()
        return str(order_number)