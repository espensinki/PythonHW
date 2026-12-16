from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

BASE_URL = "https://www.saucedemo.com/"
USERNAME_FIELD = (By.ID, "user-name")
PASSWORD_FIELD = (By.ID, "password")
LOGIN_BUTTON = (By.ID, "login-button")


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_login_page(self):
        self.driver.get(BASE_URL)
        self.driver.maximize_window()

    def login(self, username, password):
        login_field = self.wait.until(
            EC.presence_of_element_located(USERNAME_FIELD))
        login_field.send_keys(username)
        password_field = self.driver.find_element(*PASSWORD_FIELD)
        password_field.send_keys(password)
        self.wait.until(EC.element_to_be_clickable(LOGIN_BUTTON)).click()
