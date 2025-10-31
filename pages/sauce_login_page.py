from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SauceLoginPage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.URL = "https://www.saucedemo.com/"
        
    USER_INPUT = (By.ID, "user-name")
    PASS_INPUT = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")

    def load(self):
        self.driver.get(self.URL)

    def enter_username(self, user):
        # Tunggu field SEBELUM mengetik
        self.wait.until(EC.visibility_of_element_located(self.USER_INPUT)).send_keys(user)

    def enter_password(self, pwd):
        # Tunggu field SEBELUM mengetik
        self.wait.until(EC.visibility_of_element_located(self.PASS_INPUT)).send_keys(pwd)
        
    def click_login(self):
        # Tunggu tombol SEBELUM mengeklik
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BTN)).click()

    def login(self, user, pwd):
        self.load()
        self.enter_username(user)
        self.enter_password(pwd)
        self.click_login()