from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class CartPage(BasePage):

    CART_LINK = (By.LINK_TEXT, "Shopping cart")
    PRODUCT_NAME = (By.CLASS_NAME, "product-name")
    REMOVE_CHECKBOX = (By.NAME, "removefromcart")
    UPDATE_CART_BUTTON = (By.NAME, "updatecart")

    def open(self):
        self.click(self.CART_LINK)

    def is_product_in_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCT_NAME)

        for product in products:
            if product_name in product.text:
                return True

        return False

    def remove_product(self):
        self.click(self.REMOVE_CHECKBOX)
        self.click(self.UPDATE_CART_BUTTON)

        WebDriverWait(self.driver, 10).until(
            expected_conditions.invisibility_of_element_located(
                self.PRODUCT_NAME
            )
        )
