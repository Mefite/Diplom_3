import allure
from .base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    @allure.step('Нажать на кнопку "Конструктор"')
    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Проверка отображения раздела Конструктор')
    def is_constructor_visible(self):
        try:
            self.wait_for_element_visible(MainPageLocators.CONSTRUCTOR_TITLE, timeout=5)
            return True
        except:
            return False

    @allure.step('Нажать на кнопку "Лента заказов"')
    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step('Проверка отображения раздела Лента заказов')
    def is_order_feed_visible(self):
        try:
            self.wait_for_element_visible(MainPageLocators.ORDER_FEED_TITLE, timeout=5)
            return True
        except:
            return False
        
    @allure.step('Нажать на кнопку "Личный аккаунт"')
    def click_personal_account(self):
        self.click_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step('Нажать на кнопку ингридиента')
    def click_ingredient(self):
        self.click_element(MainPageLocators.INGREDIENT_ITEM)

    @allure.step('Закрыть всплывающее окно')
    def close_popup(self):
        self.click_element(MainPageLocators.POPUP_CLOSE_BUTTON)

    @allure.step('Проверка отображения всплывающего окна')
    def is_popup_visible(self):
        try:
            self.wait_for_element_visible(MainPageLocators.POPUP, timeout=5)
            return True
        except:
            return False
        
    #def is_constructor_visible(self):
        try:
            self.wait_for_element_visible(MainPageLocators.CONSTRUCTOR_TITLE, timeout=5)
            return True
        except:
            return False

    @allure.step('Получить количество ингридиентов')
    def get_ingredient_counter(self):
        counter = self.find_element(MainPageLocators.FLUORESCENT_BUN_COUNTER)
        return int(counter.text)

    @allure.step('Добавить ингридиент в заказ')
    def add_ingredients_to_order(self):
        ingredient = self.find_element(MainPageLocators.INGREDIENT_ITEM)
        constructor = self.find_element(MainPageLocators.ORDER_PLACE)

        # Прокручиваем к ингредиенту
        self.scroll_to_element(ingredient)
        # Ждем, пока ингредиент станет видимым после прокрутки
        self.wait_for_element_visible(MainPageLocators.INGREDIENT_ITEM)

        # Перетаскивание: зажать -> переместить -> отпустить
        actions = self.create_action_chains()
        (actions
         .move_to_element(ingredient)    # Наводим на ингредиент
         .click_and_hold()               # Зажимаем ЛКМ
         .pause(0.5)                     # Держим зажатым
         .move_to_element(constructor)   # Перемещаем в конструктор
         .pause(0.5)                     # Пауза в конструкторе
         .release()                      # Отпускаем ЛКМ
         .perform())

    @allure.step('Нажать на кнопку "Оформить заказ"')
    def click_order_button(self):
        self.click_element(MainPageLocators.ORDER_BUTTON)

    @allure.step('Проверить отображение окна заказа')
    def is_order_popup_visible(self):
        try:
            self.wait_for_element_visible(MainPageLocators.POPUP_INGRIDIENT, timeout=10)
            return True
        except:
            return False

    @allure.step('Пролучить номер заказа')
    def get_order_number(self):
        try:
            # Ждем появления модального окна с номером
            self.wait_for_element_visible(MainPageLocators.ORDER_NUMBER_POPUP, timeout=10)
            # Получаем элемент с номером заказа
            number_element = self.find_element(MainPageLocators.ORDER_NUMBER_TEXT)
            order_number = number_element.text.strip()

            return order_number
        except Exception as e:
            print(f"Не удалось получить номер заказа: {e}")
            return ""
    @allure.step('Подождать закрытия окна заказа')
    def wait_for_popup_closed(self, timeout=10):
        self.wait_for_element_invisible(MainPageLocators.POPUP, timeout)