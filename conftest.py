import pytest
from data import UserData
import requests
from selenium import webdriver
from data import URLs, EndUrls
from pages.login_page import LoginPage
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser to use: chrome or firefox")

@pytest.fixture(scope="function")
def driver(request):
    browser_name = request.config.getoption("--browser")
    driver = None
    if browser_name == "chrome":
        options = ChromeOptions()
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        driver = webdriver.Firefox(options=options)

    driver.get(URLs.URL_site)
    driver.maximize_window()
    yield driver
    driver.quit()
    

@pytest.fixture
def registered_user():
    response = requests.post(
        f"{URLs.URL_base_url}{EndUrls.End_url_register}",
        json={"email": UserData.email, "password": UserData.password, "name": UserData.name}
    )
    token = response.json().get('accessToken')

    yield UserData.email, UserData.password, UserData.name, token

    if token:
        requests.delete(
            f"{URLs.URL_base_url}{EndUrls.End_url_delete}", 
            headers={'Authorization': token}
        )

@pytest.fixture
def logged_in_user(driver, registered_user):
    email, password, name, token = registered_user

    login_page = LoginPage(driver)
    login_page.click_login_button()
    login_page.login(email, password)

    return driver, email, password, name, token



   