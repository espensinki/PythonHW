from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    # 1. Откройте страницу https://the-internet.herokuapp.com/dynamic_loading/2
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
    driver.maximize_window()

    # 2. Найдите и нажмите на кнопку "Start"
    start_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='Start']"))
    )
    start_btn.click()

    # 3. Дождитесь появления текста "Hello World!"
    wait.until(
        EC.text_to_be_present_in_element((
            By.CSS_SELECTOR, "#finish h4"), "Hello World!")
    )

    # 4. Сделайте скриншот страницы
    driver.save_screenshot("lesson_06/screenshots/hello_world.png")

    # 5. Проверьте, что появившийся текст равен "Hello World!"
    text = driver.find_element(By.CSS_SELECTOR, "#finish h4").text
    assert text == "Hello World!"

    driver.quit()
