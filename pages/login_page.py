import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def tap_login_button(self):
        try:
            btn = self.wait.until(EC.element_to_be_clickable(
                (AppiumBy.XPATH, '//*[@text="Login"]')
            ))
            btn.click()
            time.sleep(2)
        except:
            pass

    def get_email_field(self):
        return self.wait.until(EC.presence_of_element_located(
            (AppiumBy.XPATH, '//android.widget.EditText[@text="Enter your email" or @hint="Enter your email"]')
        ))

    def get_password_field(self):
        return self.wait.until(EC.presence_of_element_located(
            (AppiumBy.XPATH, '//android.widget.EditText[@text="Enter your password" or @hint="Enter your password"]')
        ))

    def get_login_submit_button(self):
        return self.wait.until(EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, "Log in")
        ))

    def login(self, email, password):
        self.tap_login_button()
        email_field = self.get_email_field()
        email_field.clear()
        email_field.send_keys(email)
        password_field = self.get_password_field()
        password_field.clear()
        password_field.send_keys(password)
        time.sleep(1)
        self.get_login_submit_button().click()