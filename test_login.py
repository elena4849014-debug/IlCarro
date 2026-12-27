import pytest
from selenium import webdriver
from login_page import LoginPage


@pytest.fixture
def driver_browser():
    driver = webdriver.Chrome()
    driver.set_window_size(1920, 1080)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()

def test_login(driver_browser):
    email = "manuel@gmail.com"
    password = "Manuel12345$"

    login_page = LoginPage(driver_browser)

    login_page.open()
    login_page.login(email, password)

    assert login_page.is_logout_button_displayed()