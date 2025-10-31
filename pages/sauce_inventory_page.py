from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SauceInventoryPage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
    PAGE_TITLE = (By.CLASS_NAME, "title")
    ADD_BACKPACK_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def get_page_title_text(self):
        # Tunggu judulnya
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE)).text

    def add_backpack_to_cart(self):
        # Tunggu tombolnya
        self.wait.until(EC.element_to_be_clickable(self.ADD_BACKPACK_BTN)).click()
        
    def click_cart_icon(self):
        # Tunggu ikonnya
        self.wait.until(EC.element_to_be_clickable(self.CART_ICON)).click()