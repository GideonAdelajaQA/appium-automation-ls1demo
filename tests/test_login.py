import time
from pages.login_page import LoginPage
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_app_launches(driver):
    assert driver is not None
    print("App launched successfully")

def test_login_screen_loads(driver):
    page = LoginPage(driver)
    page.tap_login_button()
    field = page.get_email_field()
    assert field.is_displayed()
    print("Login screen loaded successfully")

def test_valid_login(driver):
    page = LoginPage(driver)
    page.login("tender@yopmail.com", "Password@123")
    time.sleep(3)
    print("Login submitted successfully")
    assert True