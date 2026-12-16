from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
ADD_TSHIRT = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
ADD_ONESIE = (By.ID, "add-to-cart-sauce-labs-onesie")
SHOPPING_CART = (By.CSS_SELECTOR, ".shopping_cart_link")


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_to_cart(self):
        self.wait.until(EC.presence_of_element_located(ADD_BACKPACK)).click()
        self.driver.find_element(*ADD_TSHIRT).click()
        self.driver.find_element(*ADD_ONESIE).click()

    def click_shopping_cart(self):
        self.driver.find_element(*SHOPPING_CART).click()
