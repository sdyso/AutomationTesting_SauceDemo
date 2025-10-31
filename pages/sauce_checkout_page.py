from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SauceCheckoutPage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
    # Step 1
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    ZIP_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    
    # Step 2
    OVERVIEW_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    FINISH_BTN = (By.ID, "finish")
    
    # Step 3
    COMPLETE_HEADER_MSG = (By.CLASS_NAME, "complete-header")

    # VERSI DIPERBAIKI: Menunggu setiap field
    def fill_checkout_form(self, first, last, zip_code):
        self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME_INPUT)).send_keys(first)
        self.wait.until(EC.visibility_of_element_located(self.LAST_NAME_INPUT)).send_keys(last)
        self.wait.until(EC.visibility_of_element_located(self.ZIP_CODE_INPUT)).send_keys(zip_code)
        
    # VERSI DIPERBAIKI: Menunggu tombol
    def click_continue(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE_BTN)).click()
        
    def get_overview_item_name_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.OVERVIEW_ITEM_NAME)).text
        
    # VERSI DIPERBAIKI: (Ini bug baru Anda) Menunggu tombol
    def click_finish(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BTN)).click()
        
    def get_complete_message_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.COMPLETE_HEADER_MSG)).text