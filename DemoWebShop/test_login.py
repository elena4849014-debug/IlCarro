from login_page import LoginPage
import pytest
from selenium import webdriver

@pytest.fixture
def driver_browser():
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    yield driver

    driver.quit()

def test_login(driver_browser):
    login_page = LoginPage(driver_browser)

    login_page.open()
    login_page.login(
        "elena_test_2026@example.com",
        "Test12345"
    )

    assert login_page.is_logout_button_displayed()