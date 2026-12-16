from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

FIRST_NAME_INPUT = (By.ID, "first-name")
LAST_NAME_INPUT = (By.ID, "last-name")
POSTAL_CODE = (By.ID, "postal-code")
CONTINUE_BUTTON = (By.ID, "continue")
TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_checkout_page(self, first_name, last_name, postal_code):
        self.wait.until(
            EC.presence_of_element_located(
                FIRST_NAME_INPUT)).send_keys(first_name)
        self.driver.find_element(*LAST_NAME_INPUT).send_keys(last_name)
        self.driver.find_element(*POSTAL_CODE).send_keys(postal_code)

        self.wait.until(EC.element_to_be_clickable(CONTINUE_BUTTON)).click()

    def get_total_price(self):
        total_price = self.wait.until(
            EC.visibility_of_element_located(TOTAL_LABEL))
        return total_price.text
