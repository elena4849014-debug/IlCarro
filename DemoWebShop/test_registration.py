from registration_page import RegistrationPage
import pytest
from selenium import webdriver

@pytest.fixture
def driver_browser():
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    yield driver

    driver.quit()

def test_registration(driver_browser):
    registration_page = RegistrationPage(driver_browser)

    registration_page.open()
    registration_page.register(
        "female",
        "Elena",
        "Test",
        "elena_test_2228@example.com",
        "Test12345"
    )
    assert registration_page.is_registration_completed()
