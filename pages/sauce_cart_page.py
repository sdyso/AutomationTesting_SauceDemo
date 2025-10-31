from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SauceCartPage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BTN = (By.ID, "checkout")

    def get_item_name_text(self):
        # Tunggu nama itemnya
        return self.wait.until(EC.visibility_of_element_located(self.ITEM_NAME)).text

    def click_checkout(self):
        # VERSI DIPERBAIKI: Tunggu tombolnya bisa diklik
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BTN)).click()