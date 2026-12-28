from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

ITEM_TITLE = (By.CLASS_NAME, "inventory_item_name")
CHECKOUT = (By.ID, "checkout")


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def get_cart_items(self):
        items = self.wait.until(
            EC.presence_of_all_elements_located(ITEM_TITLE))
        titles = []
        for item in items:
            titles.append(item.text)
        return titles

    def click_checkout(self):
        checkout_btn = self.driver.find_element(*CHECKOUT)
        checkout_btn.click()
