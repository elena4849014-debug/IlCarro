from selenium.webdriver.common.by import By


class LoginPage:
    URL = "https://icarro-v1.netlify.app/search?page=0&size=10"

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def login(self, email, password):
        self.driver.find_element(By.LINK_TEXT, "Log in").click()

        self.driver.find_element(By.NAME, "username").send_keys(email)
        self.driver.find_element(By.NAME, "password").send_keys(password)

        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    def is_logout_button_displayed(self):
        button = self.driver.find_elements(By.XPATH, "//button[text()='Log out']")
        return len(button) > 0 and button[0].is_displayed()