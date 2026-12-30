from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_remove_product_from_cart(driver):
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    product_page.open()
    product_page.add_to_cart()

    cart_page.open()
    assert cart_page.is_product_in_cart("14.1-inch Laptop")

    cart_page.remove_product()

    assert not cart_page.is_product_in_cart("14.1-inch Laptop")



