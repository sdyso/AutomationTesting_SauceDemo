import pytest
from pages.sauce_login_page import SauceLoginPage
from pages.sauce_inventory_page import SauceInventoryPage
from pages.sauce_cart_page import SauceCartPage
from pages.sauce_checkout_page import SauceCheckoutPage

# -- Data Tes --
USER = "standard_user"
PASS = "secret_sauce"

# Versi bersih tanpa penanda error
def test_successful_checkout(driver):
    
    login_page = SauceLoginPage(driver)
    inventory_page = SauceInventoryPage(driver)
    cart_page = SauceCartPage(driver)
    checkout_page = SauceCheckoutPage(driver)

    # --- 1. LOGIN ---
    print("Memulai tes login...")
    login_page.login(USER, PASS)

    # --- 2. VALIDASI & ADD TO CART ---
    print("Memvalidasi halaman inventaris...")
    assert "Products" in inventory_page.get_page_title_text(), "Bukan di halaman inventaris!"
    print("Menambah Ransel ke keranjang...")
    inventory_page.add_backpack_to_cart()
    inventory_page.click_cart_icon()

    # --- 3. VALIDASI KERANJANG & CHECKOUT ---
    print("Memvalidasi keranjang...")
    assert "Sauce Labs Backpack" in cart_page.get_item_name_text(), "Ransel tidak ada di keranjang!"
    print("Melanjutkan ke checkout...")
    cart_page.click_checkout() # (Sekarang akan menunggu)

    # --- 4. ISI FORM CHECKOUT ---
    print("Mengisi form checkout...")
    checkout_page.fill_checkout_form("Louis", "Ignatius", "12345") # (Sekarang akan menunggu)
    checkout_page.click_continue() # (Sekarang akan menunggu)

    # --- 5. VALIDASI OVERVIEW & FINISH ---
    print("Memvalidasi halaman overview...")
    assert "Sauce Labs Backpack" in checkout_page.get_overview_item_name_text(), "Item di overview salah!"
    print("Menyelesaikan pesanan...")
    checkout_page.click_finish() # (Sekarang akan menunggu)

    # --- 6. VALIDASI FINAL ---
    print("Memvalidasi pesan sukses...")
    assert "Thank you for your order!" in checkout_page.get_complete_message_text(), "Pesanan gagal!"
    
    print("\nTes E2E Checkout Berhasil!")