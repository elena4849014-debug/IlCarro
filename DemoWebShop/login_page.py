from selenium.webdriver.common.by import By

class LoginPage:

    # Locators
    email = (By.ID, "Email")
    password = (By.ID, "Password")
    login_button = (By.CSS_SELECTOR, "input[value='Log in']")
    logout_button = (By.LINK_TEXT, "Log out")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://demowebshop.tricentis.com/login")

    def login(self, email, password):
        self.driver.find_element(*self.email).send_keys(email)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.login_button).click()

    def is_logout_button_displayed(self):
        return self.driver.find_element(*self.logout_button).is_displayed()