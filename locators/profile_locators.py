from selenium.webdriver.common.by import By

class ProfilePageLocators:
    ORDER_HISTORY = (By.XPATH, "//a[contains(text(),'История заказов')]")

    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(),'Выход')]")

    ORDER_ITEMS = (By.XPATH, "//div[contains(@class, 'OrderHistory_listItem')]")