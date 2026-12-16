from lesson_07.pages.calc_page import CalcPage
from selenium import webdriver


def test_calc():
    driver = webdriver.Chrome()

    calc = CalcPage(driver)
    calc.open_calc_page()
    driver.maximize_window()
    calc.fill_delay_input("45")
    calc.click_button("7")
    calc.click_button("+")
    calc.click_button("8")
    calc.click_button("=")

    assert calc.get_result("15") == "15"

    driver.quit()
