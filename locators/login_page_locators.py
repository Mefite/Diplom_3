from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")

    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")

    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")

    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Восстановить пароль')]")

    EMAIL_INPUT = (By.XPATH, "//input[contains(@name,'name')]")

    RESET_BUTTON = (By.XPATH, "//button[contains(text(),'Восстановить')]")

    SHOW_PASSWORD_BUTTON = (By.XPATH, "//div[contains(@class, 'input_type_password')]//div[contains(@class, 'input__icon-action')]")

    ACTIVE_PASSWORD_FIELD = (By.XPATH, "//div[contains(@class, 'input_type_password') and contains(@class, 'input_status_active')]")
