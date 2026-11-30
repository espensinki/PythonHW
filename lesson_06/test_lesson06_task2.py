from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.maximize_window()

    cookie_1 = {
        "name": "SESSION",
        "value": "NTAzNTYxZDgtY2ZjZS00ZTJiLTk0M2ItNjcwMTJlMTAxZjli",
        "domain": "gitflic.ru"}
    cookie_2 = {
        "name": "SESSION",
        "value": "MTE0NTU2NmYtZDAwNi00ODRjLTk1YTUtNTFiZDc4ZmU1ODFi",
        "domain": "gitflic.ru"}

    driver.get("https://gitflic.ru/")

    driver.add_cookie(cookie_1)
    driver.refresh()
    driver.get("https://gitflic.ru/user/keep12345")
    url1 = driver.current_url
    driver.delete_all_cookies()

    driver.add_cookie(cookie_2)
    driver.refresh()
    driver.get("https://gitflic.ru/user/airsworld")
    url2 = driver.current_url

    assert url1 != url2

    driver.quit()
