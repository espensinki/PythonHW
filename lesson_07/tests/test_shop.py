from lesson_07.pages.login_page import LoginPage
from lesson_07.pages.inventory_page import InventoryPage
from lesson_07.pages.cart_page import CartPage
from lesson_07.pages.checkout_page import CheckoutPage
from selenium import webdriver

USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def test_shop():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(USERNAME, PASSWORD)

    inv_page = InventoryPage(driver)
    inv_page.add_to_cart()
    inv_page.click_shopping_cart()

    cart_page = CartPage(driver)
    cart_items = cart_page.get_cart_items()
    assert cart_items == [
        "Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie"]
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_page("Liza", "Lutz", "017900")
    total_price = checkout_page.get_total_price()
    driver.quit()

    assert total_price == "Total: $58.29"
