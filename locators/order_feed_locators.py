from selenium.webdriver.common.by import By

class OrderFeedLocators:
    ORDER_ITEMS = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem')]")

    ORDER_POPUP = ( By.XPATH, './/section[contains(@class, "Modal_modal_opened")]')

    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за все время:')]/following-sibling::p")

    TODAY_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p")

    IN_PROGRESS_ORDERS = (By.CSS_SELECTOR, "ul[class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi'] li[class='text text_type_digits-default mb-2']")