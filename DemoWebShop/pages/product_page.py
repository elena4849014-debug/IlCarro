from selenium.webdriver.common.by import By
from .base_page import BasePage


class ProductPage(BasePage):

    ADD_TO_CART_BUTTON = (By.ID, "add-to-cart-button-31")

    def open(self):
        self.driver.get("https://demowebshop.tricentis.com/141-inch-laptop")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)
