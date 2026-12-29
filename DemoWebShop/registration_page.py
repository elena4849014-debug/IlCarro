from selenium.webdriver.common.by import By

class RegistrationPage:

    # Locators
    gender_male = (By.ID, "gender-male")
    gender_female = (By.ID, "gender-female")
    first_name = (By.ID, "FirstName")
    last_name = (By.ID, "LastName")
    email = (By.ID, "Email")
    password = (By.ID, "Password")
    confirm_password = (By.ID, "ConfirmPassword")
    register_button = (By.ID, "register-button")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://demowebshop.tricentis.com/register")

    def register(self, gender, first_name, last_name, email, password):

        if gender == "male":
            self.driver.find_element(*self.gender_male).click()
        else:
            self.driver.find_element(*self.gender_female).click()

        self.driver.find_element(*self.first_name).send_keys(first_name)
        self.driver.find_element(*self.last_name).send_keys(last_name)
        self.driver.find_element(*self.email).send_keys(email)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.confirm_password).send_keys(password)
        self.driver.find_element(*self.register_button).click()

    def is_registration_completed(self):
        return "Your registration completed" in self.driver.page_source