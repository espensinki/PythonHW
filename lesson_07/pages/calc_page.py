from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class CalcPage:
    URL = ("https://bonigarcia.dev/selenium-webdriver-java/"
           "slow-calculator.html")
    SCREEN = (By.CSS_SELECTOR, ".screen")
    DELAY_INPUT = (By.ID, "delay")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 50)

    def open_calc_page(self):
        self.driver.get(self.URL)

    def fill_delay_input(self, delay):
        delay_input = self.wait.until(EC.visibility_of_element_located(
            self.DELAY_INPUT
        ))
        delay_input.clear()
        delay_input.send_keys(delay)

    def click_button(self, text):
        calc_btn = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, f"//span[text()='{text}']")))
        calc_btn.click()

    def get_result(self, expected_result):
        self.wait.until(EC.text_to_be_present_in_element(
            self.SCREEN, expected_result
        ))
        result = self.driver.find_element(*self.SCREEN).text

        return result
