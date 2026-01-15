import allure
from pages.base_page import BasePage
from locators.profile_locators import ProfilePageLocators

class ProfilePage(BasePage):
    @allure.step("Нажать кнопку 'История заказов'")
    def click_order_history(self):
        self.click_element(ProfilePageLocators.ORDER_HISTORY)

    @allure.step("Нажать кнопку 'Выход'")
    def click_logout_button(self):
        self.click_element(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Проверить номер заказа")
    def get_order_count(self):
        orders = self.find_elements(ProfilePageLocators.ORDER_ITEMS)
        return len(orders)